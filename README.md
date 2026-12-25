# Inkboard

A browser based whiteboard for handwritten notes, PDF annotation and study sessions.

## Run locally

Open `index.html` in Chrome or Edge. Choose **Import / Restore** to open a PDF or an Inkboard JSON backup.

Use the pen style menu for standard pen, marker, brush, fountain pen and pencil. Highlight, draw shapes, add text and manage pages with the toolbar.

## Drawing and lectures

Paste an image from the clipboard with **⌘V** or drag an image onto the board.

- **Smart shape** cleans up roughly drawn circles, ovals, rectangles, triangles and straight lines when you lift the pen.
- **Ink to text** opens a writing pad. You can also select ink on the board first. Write clear English lines with space between them, edit the recognized result, then insert it as text. Avoid doodles. The model can misread handwriting. The macOS app first tries Apple Vision locally. The first recognition may take a minute. If unavailable, the fallback downloads the [TrOCR model](https://huggingface.co/Xenova/trocr-small-handwritten) on first use. Accuracy varies.
- **Lecture view** opens a YouTube player on the left. Paste a video link to play it in the panel. Use + and − to adjust the panel width. The macOS launcher starts a local player on port 48732 using Python 3 when you open Inkboard. It does not start automatically at system login. Videos that disallow embedding may still require Open in YouTube.
- The quick toolbar includes zoom out, fit and zoom in.

## Study workspace

Open **Library** to create folders and subfolders, browse notebooks, move them between folders, or import a PDF directly into the current folder. Use Study workspace for bookmarks, search, flashcards, the focus timer and dashboard.

Flashcards and study activity are saved in browser storage. JSON backups include the current board's study data. Search does not recognize handwriting or text inside imported PDF images.

## Save and export

Inkboard automatically stores boards in the browser's IndexedDB for the current browser profile and file location. Browser storage can be cleared, so export JSON backups regularly.

In a browser that supports folder access, click **Choose folder** and select the folder containing your PDF. Inkboard writes an editable JSON backup there while permission is available. For boards with stored PDF or image assets, keep the companion assets JSON file beside the backup and select it when restoring. Use **⌘S** to save the browser board and export the annotated PDF to the connected folder. If no folder is connected, Inkboard downloads the PDF. Click **Export to folder** to save it manually. Use **Reconnect folder** if permission is required again.

Alternatively, use **Export** to download a PDF, PNG, JPG or JSON backup. PDF export includes all pages. PNG and JPG export the current page.

Folder access depends on browser support and permission. PDF import and rendering use PDF.js from a CDN and require internet access. Pages and thumbnails load on demand. PDF export runs locally.

## macOS launcher

Building the macOS app requires Apple command-line developer tools for the native text recognizer. From the repository directory, run:

```sh
sh scripts/build-macos-app.sh
open build/Inkboard.app
```

The launcher starts the local lecture player and opens the bundled board in Chrome, or the default browser if Chrome is unavailable. Its bundled file location differs from a separately opened HTML file. Export a JSON backup before switching and restore it in the new location.

## Disclaimer

Inkboard is provided “as is”, without warranties of any kind. To the extent permitted by applicable law, the authors and copyright holders are not liable for claims, damages or other liability arising from use of the software, including errors or loss of data. Keep independent backups of important notes. See the [MIT License](LICENSE) for the full terms.

## License

MIT. See [LICENSE](LICENSE).

## Author and maintainer

[UVII555](https://github.com/UVII555) maintains Inkboard.
