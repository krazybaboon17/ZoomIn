from pypdf import PdfReader
import subprocess
import requests

API_URL = "https://xrayapi-two.vercel.app/xray/index"

def getRelevantPages(word, file):
    
    reader = PdfReader(file)
    x = []
    for page in reader.pages:
        if word in page.extract_text():
            x.append(page.extract_text())
    return x
def getPdf():
    script = """
        tell application "System Events"
            if not (exists process "Preview") then return ""
        end tell

        tell application "Preview"
            if (count of documents) > 0 then
                return path of front document
            else
                return ""
            end if
        end tell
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
        prompt = f"Summarize the following context with respect to the word '{word}':\n\n{strContext}"
    else:
        prompt = "Act like a Kindle X-Ray feature for the word: " + word + " and give me a summary like Kindle X-Ray does. Keep in mind, I am not able to give you context like Kindle X-Ray does because the context was not retrievable"
    result = requests.post(
        API_URL,
        data = prompt.encode("utf-8"),
        timeout = 60,
    )
    result.raise_for_status()
    return result.text.strip()
print(getXraySummary("individuality", getRelevantPages("individuality", getPdf())))



