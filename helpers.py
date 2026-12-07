import re

_TS_RE = re.compile(r"^(\\d{1,2}:\\d{2}:\\d{2}),(\\d{3})\\s*-->\\s*(\\d{1,2}:\\d{2}:\\d{2}),(\\d{3})(.*)$")
_INDEX_RE = re.compile(r"^\\d+$")


def normalize_banner_item(item: dict) -> dict | None:
    subject = item.get("subject") or {}
    title = item.get("title") or subject.get("title")
    if not title or "Communities" in title:
        return None
    return {
        "name": title,
        "poster_url": (item.get("image") or {}).get("url") or (subject.get("cover") or {}).get("url"),
        "slug": item.get("detailPath") or subject.get("detailPath"),
        "subject_id": subject.get("subjectId"),
        "badge": subject.get("corner"),
    }


def normalize_subject_item(sub: dict) -> dict | None:
    return {
        "name": sub.get("title"),
        "poster_url": (sub.get("cover") or {}).get("url"),
        "slug": sub.get("detailPath"),
        "subject_id": sub.get("subjectId"),
        "badge": sub.get("corner"),
        "rating": sub.get("imdbRatingValue"),
    }


def srt_to_vtt(srt: str) -> str:
    text = srt.replace("\\r\\n", "\\n").replace("\\r", "\\n")
    out: list[str] = ["WEBVTT", ""]
    for line in text.split("\\n"):
        stripped = line.strip()
        if _INDEX_RE.match(stripped):
            continue
        m = _TS_RE.match(stripped)
        if m:
            out.append(f"{m.group(1)}.{m.group(2)} --> {m.group(3)}.{m.group(4)}{m.group(5)}")
            continue
        if not stripped:
            if out and out[-1] != "":
                out.append("")
            continue
        out.append(line)
    while out and out[-1] == "":
        out.pop()
    return "\\n".join(out) + "\\n"


def _quality_value(stream: dict) -> int:
    raw = stream.get("quality") or stream.get("resolutions") or stream.get("resolution") or 0
    match = re.search(r"(\\d+)", str(raw))
    return int(match.group(1)) if match else 0


def _is_mp4(stream: dict) -> bool:
    fmt = str(stream.get("format") or "").lower()
    url = str(stream.get("url") or "").lower()
    return fmt == "mp4" or (not fmt and ".mp4" in url)


def pick_mp4_stream(streams: list, res: str) -> dict | None:
    if not streams:
        return None

    candidates = [s for s in streams if _is_mp4(s)]
    if not candidates:
        candidates = [s for s in streams if str(s.get("format") or "").lower() not in {"dash", "mpd"}]
    if not candidates:
        return None

    # The Termux verification confirmed Web CDN MP4 as the playable path.
    web_cdn = [s for s in candidates if str(s.get("source") or "").lower().startswith("web cdn")]
    if web_cdn:
        candidates = web_cdn

    if res == "best" or not res:
        return max(candidates, key=_quality_value)

    target = _quality_value({"quality": res})
    if target:
        exact = [s for s in candidates if _quality_value(s) == target]
        if exact:
            return exact[0]
    return max(candidates, key=_quality_value)
