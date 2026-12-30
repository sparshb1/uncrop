# Uncrop

You crop a screenshot, send the document, and assume the rest is gone. In Word and PowerPoint it usually isn't. Uncrop shows what's still there.

![A cropped-out fake PIN being revealed](docs/screenshot.png)

## Try it
Open the [live demo](https://sparshb1.github.io/uncrop/) and click **Try the sample**. Your files stay in your browser.

## Why it happens
A crop is saved as a few numbers beside the original picture. To remove the hidden part for good, use **Compress Pictures** in desktop Office and delete cropped areas.

## What it can miss
Old `.doc` and `.ppt` files, legacy-style crops and pictures hidden behind shapes aren't covered.

Built with [JSZip](https://stuk.github.io/jszip/) (MIT). Only inspect files you're allowed to.
