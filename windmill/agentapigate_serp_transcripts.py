"""Windmill script: Fetch Google SERP + Video Subtitles via AgentAPIGate.

Docs & API Key: https://agentapigate.ai/?utm_source=windmill&utm_medium=script&utm_campaign=serp_subtitles
"""
import json
import urllib.parse
import urllib.request
from typing import Any, Dict


def main(
    api_key: str,
    query: str = "ai workflow automation",
    video_url: str = "https://www.youtube.com/watch?v=jNQXAC9IVRw",
    limit: int = 5,
) -> Dict[str, Any]:
    def get_json(path: str, params: Dict[str, Any]) -> Dict[str, Any]:
        url = f"https://api.agentapigate.ai{path}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url, headers={"X-API-Key": api_key, "User-Agent": "agentapigate-windmill/1.0"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))

    serp = get_json("/v1/search/google/web", {"q": query, "limit": limit, "format": "compact"})
    subs = get_json("/v1/media/short-video/subtitles", {"url": video_url})
    return {
        "serp_count": len((serp.get("data") or {}).get("items") or []),
        "serp_items": (serp.get("data") or {}).get("items") or [],
        "video_transcript": (subs.get("data") or {}).get("text", ""),
        "video_srt": (subs.get("data") or {}).get("srt", ""),
    }
