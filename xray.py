from pypdf import PdfReader
import subprocess
import requests

import trafilatura

API_URL = "https://xrayapi-two.vercel.app/xray/index"

def getRelevantPages(word, file):
    
    if not file:
        return ""
    if isinstance(file, str) and file.startswith("urlContent"):
        return [file[len("urlContent"):]]
    reader = PdfReader(file)
    x = []
    for page in reader.pages:
        if word.lower() in (page.extract_text() or "").lower():
            x.append(page.extract_text())
    return x
def getUrl():
    script = """
        tell application "System Events"
            set frontApp to name of first application process whose frontmost is true
        end tell
        if frontApp is "Google Chrome" then
            tell application "Google Chrome" to return URL of active tab of front window
        else if frontApp is "Safari" then
            tell application "Safari" to return URL of front document
        end if
        return "APP: " & frontApp
        """

    result = subprocess.run(["osascript", "-e", script], capture_output = True, text = True)
    url = result.stdout.strip()
    if result.stderr:
        print("Error getting URL:", result.stderr)
    print(url)
    
    if "pdf" in url.lower():
        print("entered")
        import io
        return io.BytesIO(requests.get(url).content)
    if url.startswith("http"):
        print(url)
        fetched = trafilatura.fetch_url(url)
        content = trafilatura.extract(fetched, output_format = "markdown")
        if content:
            y = "urlContent" + content
        else:
            y = None
        return y
    else:
        return None
def getPdfOrUrl():
    urlContent = getUrl()
    if urlContent:
        return urlContent
    if subprocess.run(["pgrep", "-x", "Preview"], capture_output = True).returncode != 0:
        return None
    script = """
    tell application "System Events"
        set frontApp to name of first application process whose frontmost is true
    end tell
    if frontApp is "Preview" then
        tell application "Preview"
            if (count of documents) > 0 then
                return path of front document
            else
                return ""
            end if
        end tell
    end if
    """
    result = subprocess.run(["osascript", "-e", script], capture_output = True, text = True)
    filepath = result.stdout.strip()
    if filepath:
        print(filepath)
        return filepath
    else:
        return None
def getXraySummary(word, context):
    strContext = "\n".join(context)[:6000]
    if strContext.strip():
        prompt = f"Summarize the following context with respect to the word '{word}':\n\n{strContext} in strictly 100 words or less. Do not give me any context or headers, just one block of text with the summary. Keep the focus on the word " + word + " since this is supposed to be a summary of how that word is used in context of this article"
    else:
        prompt = "Act like a Kindle X-Ray feature for the word: " + word + " and give me a summary like Kindle X-Ray does. Keep in mind, I am not able to give you context like Kindle X-Ray does because the context was not retrievable in strictly 100 words or less. Do not give me any context or headers, just one block of text with the summary. Keep the focus on the word " + word + " since this is supposed to be a summary of how that word is used in context of this article"
    result = requests.post(
        API_URL,
        data = prompt.encode("utf-8"),
        timeout = 60,
    )
    result.raise_for_status()
    return result.text.strip()




