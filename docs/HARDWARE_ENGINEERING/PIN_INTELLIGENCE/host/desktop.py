"""Optional pywebview desktop shell for the local EPF web UI.
Install pywebview separately, start the host service first, then run this file.
"""
import webbrowser

URL = "http://127.0.0.1:8765/"

try:
    import webview
except ImportError:
    webbrowser.open(URL)
else:
    webview.create_window("EKTA EPF-01", URL, width=1180, height=780, min_size=(760, 560))
    webview.start()
