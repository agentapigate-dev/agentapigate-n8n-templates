"""Drop-in LangChain & CrewAI tool wrapper for AgentAPIGate real-time data APIs.

Get a pay-per-call API key ($0 monthly lock-in):
https://agentapigate.ai/?utm_source=langchain&utm_medium=python_tool&utm_campaign=templates_repo
"""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

BASE_URL = "https://api.agentapigate.ai"


class AgentAPIGateClient:
    """Zero-dependency HTTP client for 860+ pay-per-call AgentAPIGate endpoints."""

    def __init__(self, api_key: Optional[str] = None, timeout: int = 45) -> None:
        self.api_key = api_key or os.environ.get("AGENTAPIGATE_API_KEY", "")
        if not self.api_key:
            raise ValueError(
                "Missing AGENTAPIGATE_API_KEY. Create one at "
                "https://agentapigate.ai/?utm_source=langchain&utm_medium=python_tool&utm_campaign=templates_repo"
            )
        self.timeout = timeout

    def call(self, path: str, params: Dict[str, Any], fmt: str = "compact") -> Dict[str, Any]:
        qs = {k: str(v) for k, v in params.items() if v is not None and v != ""}
        qs.setdefault("format", fmt)
        url = f"{BASE_URL}{path}?{urllib.parse.urlencode(qs)}"
        req = urllib.request.Request(
            url,
            headers={
                "X-API-Key": self.api_key,
                "User-Agent": "agentapigate-langchain-tool/1.0",
            },
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def short_video_subtitles(self, url: str, language: str = "en") -> Dict[str, Any]:
        """Extract JSON segments, SRT, and VTT subtitles for YouTube/TikTok/Reels/MP4."""
        return self.call("/v1/media/short-video/subtitles", {"url": url, "language": language}, fmt="json")

    def google_web_search(self, query: str, limit: int = 5) -> Dict[str, Any]:
        """Fetch structured Google organic search results."""
        return self.call("/v1/search/google/web", {"q": query, "limit": limit})

    def linkedin_jobs_search(self, query: str, location: str = "United States", limit: int = 10) -> Dict[str, Any]:
        """Fetch live LinkedIn job postings for B2B hiring-intent detection."""
        return self.call("/v1/linkedin/jobs/search", {"query": query, "location": location, "limit": limit})


def build_langchain_tools(api_key: Optional[str] = None):
    """Return LangChain StructuredTool instances when langchain-core is installed."""
    from langchain_core.tools import StructuredTool

    client = AgentAPIGateClient(api_key=api_key)
    return [
        StructuredTool.from_function(
            func=client.short_video_subtitles,
            name="agentapigate_short_video_subtitles",
            description="Extract transcript text, SRT, and VTT subtitles from any YouTube, TikTok, Instagram Reels, or MP4 URL.",
        ),
        StructuredTool.from_function(
            func=client.google_web_search,
            name="agentapigate_google_web_search",
            description="Search Google Web SERP and return compact structured results for RAG.",
        ),
        StructuredTool.from_function(
            func=client.linkedin_jobs_search,
            name="agentapigate_linkedin_jobs_search",
            description="Find live job openings on LinkedIn by role keyword and location.",
        ),
    ]


if __name__ == "__main__":
    client = AgentAPIGateClient()
    print(json.dumps(client.google_web_search("n8n workflow automation", limit=3), indent=2))
