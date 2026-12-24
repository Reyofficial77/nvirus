# NVirus

A GDI "epilepsy" trojan for Windows that runs a 3-minute full-screen
flashing overlay, encrypts and exfiltrates user files, hijacks the boot
path (MBR on legacy, `bootmgfw.efi` on UEFI), and blue-screens.

Ships as a fake Google Chrome — `chrome.exe`, Chrome icon, Chrome version
resource, signed-looking metadata.