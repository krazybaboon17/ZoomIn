from pypdf import PdfReader
import subprocess
import requests
import urllib  
import trafilatura
import os

API_URL = "https://xrayapi-two.vercel.app/xray/index"

def getRelevantPages(word, file):
    
    if not file:
        return ""
    if isinstance(file, str) and file.startswith("urlContent"):
        return [file[len("urlContent"):]]
    try :
        reader = PdfReader(file)
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return []
    x = []
    for page in reader.pages:
        if word.lower() in (page.extract_text() or "").lower():
            x.append(page.extract_text())
    if not x:
        x = [p.extract_text() or "" for p in reader.pages[:2]]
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
    if url.startswith("file://"):
        url = urllib.parse.unquote(url[len("file://"):])
        return url
    if "pdf" in url.lower() and url.startswith("http"):
        print("entered")
        import io
        return io.BytesIO(requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15).content)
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
                try
                    return path of front document
                on error
                    return POSIX path of (file of front document as alias)
                end try
            else
                return ""
            end if
        end tell
    end if
    """
    result = subprocess.run(["osascript", "-e", script], capture_output = True, text = True)
    filepath = result.stdout.strip()
    if filepath and filepath.lower().endswith(".pdf") and os.path.exists(filepath):
        print(filepath)
        return filepath
    else:
        return None
def getXraySummary(word, context):
    strContext = "\n".join(context)
    x = strContext.lower().find(word.lower())
    strContext = strContext[max(0, x - 3000): x + 3000] if x != -1 else strContext
    if strContext.strip():
        prompt = f"Summarize the following context with respect to the word '{word}':\n\n{strContext} in strictly 100 words or less. Do not give me any context or headers, just one block of text with the summary. Keep the focus on the word " + word + " since this is supposed to be a summary of how that word is used in context of this article. If you want to bold a word, put the asterisk symbol immediately before and after that word. Use this asterisk to bold any time you mention the word you are describing."
    else:
        prompt = "Act like a Kindle X-Ray feature for the word: " + word + " and give me a summary like Kindle X-Ray does. Keep in mind, I am not able to give you context like Kindle X-Ray does because the context was not retrievable in strictly 100 words or less. Do not give me any context or headers, just one block of text with the summary. Keep the focus on the word " + word + " since this is supposed to be a summary of how that word is used in context of this article. If you want to bold a word, put the asterisk symbol immediately before and after that word. Use this asterisk to bold any time you mention the word you are describing."
    try:
        result = requests.post(
        API_URL,
        data = prompt.encode("utf-8"),
        timeout = 60,
        )
        result.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error during request: {e}")
        return "<Error retrieving summary>"
    
    return result.text.strip()




