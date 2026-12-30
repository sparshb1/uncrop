# Uncrop

Cropped a screenshot in Word or PowerPoint? The hidden part is usually still inside the file. Uncrop shows it.

![A cropped-out fake PIN being revealed](docs/screenshot.png)

## Features
- Reads .docx, .pptx and .xlsx files in the browser, with no uploads
- Shows the full stored picture, with the visible area outlined
- Saves the full picture

## Run
Open `index.html` and choose `sample.docx`.

## How it works
Office files are ZIP archives. A crop is usually saved as numbers (`srcRect`) beside an untouched image. Uncrop reads both.

## Fix a leak
In desktop Office, use **Compress Pictures** with **Delete cropped areas of pictures** selected, save a copy, then check the copy here.

## Limitations
- Older .doc, .ppt and .xls files, legacy VML crops and password-protected files are not supported.
- Images hidden by shapes or placed off the page are not reported.
- Some formats, such as EMF and TIFF, have no preview.

## Credits
Includes [JSZip](https://stuk.github.io/jszip/) 3.10.1, used under the MIT license.

Use it only on files you own or may review.
