# AgentAPIGate Workflow Templates (n8n, Dify, LangChain & Windmill)

Ready-to-import automation templates powered by [AgentAPIGate](https://agentapigate.ai/?utm_source=github_template&utm_medium=readme&utm_campaign=n8n_templates) — **860+ real-time web, search, video subtitle, e-commerce, and B2B data APIs** behind one pay-per-call API key and remote MCP server.

- Zero monthly lock-in — pay only per successful call (`$0` on empty/error responses)
- Works with standard built-in HTTP Request nodes in n8n (no custom package required), plus Dify OpenAPI 3.1 import, LangChain/CrewAI, and Windmill
- Every endpoint and query parameter in this repository is live-tested against `https://api.agentapigate.ai/openapi.json`

## 5-Minute Quickstart (n8n)

1. Create a pay-per-call API key at [agentapigate.ai](https://agentapigate.ai/?utm_source=github_template&utm_medium=quickstart&utm_campaign=n8n_templates) (instant signup, no credit card required to test eligible endpoints).
2. Download any `.json` file from [`workflows/`](./workflows/) and import it into n8n (**Workflows -> Import from File**).
3. Create one **Header Auth** credential in n8n:
   - **Name**: `X-API-Key`
   - **Value**: your `aag_live_...` API key
4. Open the **Set ...** config node, customize your URL or search query, and click **Execute workflow**.

## Included n8n Workflows

| Workflow JSON | Use Case | Live Endpoints Used |
| :--- | :--- | :--- |
| [`01-youtube-short-video-uncaptioned-subtitles-rag.json`](./workflows/01-youtube-short-video-uncaptioned-subtitles-rag.json) | 22-node (18 functional + 4 sticky notes) batch production pipeline: Schedule/Webhook -> Google Sheets queue -> SplitInBatches -> subtitle extraction (JSON/SRT/VTT) -> IF error branch (Sheets + Slack) -> 500-token sliding-window RAG chunker -> OpenAI chapter summary -> Qdrant Vector Store + Sheets sync | `GET /v1/media/short-video/subtitles` |
| [`02-amazon-etsy-shein-price-review-monitor.json`](./workflows/02-amazon-etsy-shein-price-review-monitor.json) | Daily multi-marketplace price & catalog monitor across Amazon, Etsy, and Shein with threshold alerting | `GET /v1/amazon/products/search`, `GET /v1/commerce/etsy/search`, `GET /v1/ecommerce/shein/search` |
| [`03-b2b-zoominfo-linkedin-jobs-crm-signals.json`](./workflows/03-b2b-zoominfo-linkedin-jobs-crm-signals.json) | Combine ZoomInfo target accounts with live LinkedIn Jobs hiring intent to score CRM-ready leads | `GET /v1/b2b/zoominfo/directory`, `GET /v1/linkedin/jobs/search` |
| [`04-tiktok-reels-viral-hook-subtitle-pipeline.json`](./workflows/04-tiktok-reels-viral-hook-subtitle-pipeline.json) | Find top-performing TikTok & Instagram Reels in any niche and extract the winning opening 5-second hook | `GET /v1/tiktok/search/videos`, `GET /v1/instagram/reels/search`, `GET /v1/media/short-video/subtitles` |
| [`05-google-serp-trends-competitor-traffic-monitor.json`](./workflows/05-google-serp-trends-competitor-traffic-monitor.json) | Weekly SEO & competitor traffic brief combining Google Web SERP, 90-day Google Trends, and domain visits | `GET /v1/search/google/web`, `GET /v1/search/google/trends_interest`, `GET /v1/b2b/similarweb/overview` |

## Other Agent & Workflow Frameworks

- **Dify Custom Tool**: Import [`dify/agentapigate-openapi-3.1.yaml`](./dify/agentapigate-openapi-3.1.yaml) in **Dify -> Tools -> Custom -> Create Custom Tool**, choose **API Key (Header: `X-API-Key`)**, and expose 15 real-time tools to any Dify Agent or Chatflow.
- **LangChain & CrewAI**: Copy [`langchain/agentapigate_tool.py`](./langchain/agentapigate_tool.py), set `AGENTAPIGATE_API_KEY`, and call `build_langchain_tools()`.
- **Windmill**: Import [`windmill/agentapigate_serp_transcripts.py`](./windmill/agentapigate_serp_transcripts.py) as a Python script.
- **MCP (Claude Desktop / Cursor / Windsurf)**: Connect directly to `https://mcp.agentapigate.ai/mcp` — see [agentapigate.ai/mcp](https://agentapigate.ai/mcp?utm_source=github_template&utm_medium=readme&utm_campaign=n8n_templates).

## License

MIT — see [`LICENSE`](./LICENSE). Support: `support@agentapigate.ai`.
