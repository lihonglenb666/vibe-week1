"""
天气 MCP Server（课程第 12 讲上机 B）

数据源：wttr.in 免费接口，无需任何 API Key
能力：只读 —— 只提供 get_weather 一个 Tool，不写任何数据
运行：由 MCP 客户端以 stdio 方式拉起，不需要手动双击

城市名建议用英文或拼音（Beijing / Zhengzhou），中文不一定能识别。
"""

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")


@mcp.tool()
def get_weather(city: str) -> str:
    """查询指定城市的当前天气（数据源 wttr.in，无需 API Key）。"""
    resp = httpx.get(f"https://wttr.in/{city}?format=j1", timeout=15)
    resp.raise_for_status()
    cur = resp.json()["current_condition"][0]
    desc = cur["weatherDesc"][0]["value"]
    return (
        f"{city}：{desc}，气温 {cur['temp_C']}°C，"
        f"体感 {cur['FeelsLikeC']}°C，湿度 {cur['humidity']}%"
    )


if __name__ == "__main__":
    mcp.run()
