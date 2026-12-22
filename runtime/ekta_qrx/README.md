# ekta-qrx Python Reference Package

Python reference implementation for the QRX binary envelope. Requires Python 3.10+ and uses only the standard library for encode/decode. Install qrcode[pil] separately for optional PNG generation.

## CLI
    python -m ekta_qrx encode input.bin output.qrx.json --media-type application/octet-stream --compress
    python -m ekta_qrx decode output.qrx.json restored.bin
    python -m ekta_qrx qr output.qrx.json output.png

The QR command creates a standard QR PNG through the optional qrcode package. This package does not implement a QR encoder or decoder itself. Decoded content is data only; no command, script, URL or macro is executed.
