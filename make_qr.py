"""
QR code generator for the digital business card.

Usage (run from the 이선미 folder):
  python make_qr.py contact              -> qr-contact.png (vCard: name, org, title)
  python make_qr.py page https://...     -> qr-page.png    (QR for the deployed card page URL)
"""
import sys
import qrcode

CONTACT_VCARD = "\r\n".join([
    "BEGIN:VCARD",
    "VERSION:3.0",
    "N;CHARSET=UTF-8:이;선미;;;",
    "FN;CHARSET=UTF-8:이선미",
    "ORG;CHARSET=UTF-8:Collective Joy Consulting",
    "TITLE;CHARSET=UTF-8:협력연구원",
    "END:VCARD",
]) + "\r\n"


def make(data: str, out_path: str) -> None:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=12,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out_path)
    print(f"saved {out_path}")


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    mode = sys.argv[1]
    if mode == "contact":
        make(CONTACT_VCARD, "qr-contact.png")
    elif mode == "page":
        if len(sys.argv) < 3:
            print("page mode needs a URL: python make_qr.py page https://example.com/")
            sys.exit(1)
        print("page QR moved to make_qr_page.py: python make_qr_page.py <URL>")
        sys.exit(1)
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
