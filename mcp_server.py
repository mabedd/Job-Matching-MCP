from mcp.server.fastmcp import FastMCP
from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs

mcp = FastMCP('job-matching')

async def get_linkedin_jobs(search_query: str, location: str = "india", rows: int = 60) -> list[dict]:
    return fetch_linkedin_jobs(search_query, location, rows)

async def get_naukri_jobs(search_query: str, location: str = "india", rows: int = 60) -> list[dict]:
    return fetch_naukri_jobs(search_query, location, rows)

if __name__ == "__main__":
    mcp.run(transport='stdio')