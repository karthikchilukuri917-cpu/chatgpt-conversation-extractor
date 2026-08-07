from playwright.sync_api import sync_playwright


class Browser:
    """
    Browser wrapper used for debugging ChatGPT share pages.
    """

    def __init__(self, headless=True):

        self.headless = headless

    def fetch_html(self, url):

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=self.headless
            )

            page = browser.new_page()

            ####################################################################
            # Network Debug
            ####################################################################

            def on_request(request):

                print(f"\nREQUEST : {request.method}")
                print(request.url)

            def on_response(response):

                print(f"\nRESPONSE : {response.status}")
                print(response.url)

                try:

                    content_type = response.headers.get(
                        "content-type",
                        ""
                    )

                    if "application/json" in content_type:

                        print("-" * 80)
                        print("JSON RESPONSE")

                        body = response.text()

                        print(body[:3000])

                        print("-" * 80)

                except Exception:

                    pass

            page.on(
                "request",
                on_request
            )

            page.on(
                "response",
                on_response
            )

            ####################################################################

            page.goto(
                url,
                wait_until="networkidle",
                timeout=60000
            )

            page.wait_for_timeout(
                5000
            )

            print("\n")
            print("=" * 120)
            print("PAGE TITLE")
            print("=" * 120)
            print(page.title())

            html = page.content()

            print("\n")
            print("=" * 120)
            print("HTML SIZE")
            print("=" * 120)
            print(len(html))

            browser.close()

            return html