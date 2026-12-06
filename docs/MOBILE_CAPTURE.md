# DermAI - Photo Capture

The analysis screen has two buttons: **Choose image** (file or gallery) and **Take photo**. A captured photo goes through the same preview, upload, validation, quality check and analysis steps as any other image.

## How Take photo works
- **Phone or tablet:** a file input with `capture="environment"` opens the device camera app (rear camera). The browser returns the photo as a JPEG.
- **Computer:** the page asks for camera permission (`getUserMedia`), shows a live preview, and Capture saves one frame as a JPEG (`camera-<time>.jpg`) at the camera resolution (up to 1920 x 1080). Cancel or Close stops the camera. Browsers ignore the `capture` attribute on computers, which is why the in-page camera is used there.

## Requirements and limits
- Camera access needs HTTPS or `localhost`. Over plain HTTP on a local network address, phones and some browsers block live camera access; the phone camera-app path through the file input is not affected.
- If permission is denied, no camera is found or the camera is busy, the page shows a specific message.
- The upload limit is 10 MB; the image must be JPEG or PNG.
- The blur threshold was validated on 224 x 224 images from PAD-UFES-20, not on full-resolution phone or webcam photos, so quality warnings on such photos need checking with real captures.
- On-device cropping and rotation are not implemented.
