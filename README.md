# ZXH MOVIEBOX STREAM API

**ZXH OFFICIAL · Powered by ZULQARNAIN X HAIDER**

Independent deployment based on the MIT-licensed upstream project [faisaljs/Moviebox-API](https://github.com/faisaljs/Moviebox-API). Original copyright and license are retained in [LICENSE](LICENSE). Not affiliated with MovieBox.

## Run locally

```bash
pip install -r requirements.txt
python main.py
```

Health: `/health` · Docs: `/docs` · Search: `/search?q=...` · Details: `/detail/{slug}` · Stream metadata: `/api/stream/{subject_id}`.

## Deployment

A Vercel FastAPI entrypoint is included at `api/index.py`. For sustained media proxying and long-lived connections, use the included Dockerfile on a container host with suitable request-duration limits.

Upstream source: [faisaljs/Moviebox-API](https://github.com/faisaljs/Moviebox-API) · MIT License.

**Brand Always ZXH-OFFICIAL**