from bs4 import BeautifulSoup
import requests
import aiohttp
import asyncio



def scrape_website(url: str) -> str:

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")

        # Remove unwanted tags
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        # Basic cleaning
        text = " ".join(text.split())

        return text[:5000]

    except Exception as e:

        return f"Error scraping {url}: {str(e)}"




async def async_scrape_website(url: str):

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        timeout = aiohttp.ClientTimeout(total=10)

        async with aiohttp.ClientSession(
            headers=headers,
            timeout=timeout
        ) as session:

            async with session.get(url) as response:

                html = await response.text()

                soup = BeautifulSoup(html, "lxml")

                # Remove unwanted tags
                for tag in soup(["script", "style", "noscript"]):
                    tag.decompose()

                text = soup.get_text(
                    separator=" ",
                    strip=True
                )

                text = " ".join(text.split())

                return {
                    "url": url,
                    "content": text[:5000]
                }

    except Exception as e:

        return {
            "url": url,
            "content": f"Error scraping: {str(e)}"
        }
