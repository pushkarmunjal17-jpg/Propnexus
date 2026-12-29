import os
from PIL import Image, ImageDraw, ImageFont

# Dimensions for high-res brochure pages (e.g. 1200 x 1697, approx A4 aspect ratio 1:1.414)
W, H = 1200, 1697

# Palette
INK = (20, 18, 15)        # #14120F
BONE = (246, 242, 234)     # #F6F2EA
BONE_PURE = (250, 248, 244)
BRASS = (169, 129, 47)     # #A9812F
BRASS_LIGHT = (196, 158, 74)
RUST = (140, 63, 39)       # #8C3F27
SLATE = (86, 90, 99)       # #565A63
WHITE = (255, 255, 255)

pages_data = [
    {
        "filename": "brochure-cover.jpg",
        "title": "TAKE PROPNEXUS WITH YOU",
        "subtitle": "PRIVATE REAL ESTATE ADVISORY & CURATED RESIDENCES",
        "page_num": "01",
        "label": "BROCHURE COVER 2026",
        "accent": "THE 2026 COLLECTION",
        "bg_dark": True
    },
    {
        "filename": "brochure-p2.jpg",
        "title": "ABOUT PROPNEXUS",
        "subtitle": "CRAFTING CLARITY IN EVERY ADDRESS",
        "page_num": "02",
        "label": "ABOUT OUR FIRM",
        "accent": "CONFIDENTIAL & INSTITUTIONAL ADVISORY",
        "bg_dark": False
    },
    {
        "filename": "brochure-p3.jpg",
        "title": "OUR SERVICES",
        "subtitle": "BESPOKE ACQUISITIONS, VALUATIONS & SPATIAL PREVIEWS",
        "page_num": "03",
        "label": "PRIVATE CLIENT SERVICES",
        "accent": "DIGITAL-FIRST LUXURY TRANSACTIONS",
        "bg_dark": False
    },
    {
        "filename": "brochure-p4.jpg",
        "title": "FEATURED LISTINGS",
        "subtitle": "CURATED TROPHY RESIDENCES PRICED IN LAKH & CRORE",
        "page_num": "04",
        "label": "CURATED PORTFOLIO",
        "accent": "CHANDIGARH · MUMBAI · GURUGRAM · BENGALURU",
        "bg_dark": False
    },
    {
        "filename": "brochure-p5.jpg",
        "title": "HOW A DEAL WORKS",
        "subtitle": "DIRECT INTELLIGENCE MATCHING TO FRICTIONLESS DIGITAL CLOSING",
        "page_num": "05",
        "label": "THE PROPNEXUS PROTOCOL",
        "accent": "FOUR-STAGE TRANSACTION ARCHITECTURE",
        "bg_dark": False
    },
    {
        "filename": "brochure-p6.jpg",
        "title": "CITIES WE SERVE",
        "subtitle": "CHANDIGARH, MOHALI, PANCHKULA, GURUGRAM, MUMBAI & BENGALURU",
        "page_num": "06",
        "label": "METROPOLITAN DESKS",
        "accent": "ESTABLISHED HUBS ACROSS PREMIER CORRIDORS",
        "bg_dark": False
    },
    {
        "filename": "brochure-p7.jpg",
        "title": "CONTACT & PRIVATE DESK",
        "subtitle": "SCO 45, SECTOR 17, CHANDIGARH · HELLO@PROPNEXUS.IN",
        "page_num": "07",
        "label": "DIRECT ENGAGEMENT",
        "accent": "RESERVE A PRIVATE CLIENT SESSION",
        "bg_dark": True
    }
]

images = []

for p in pages_data:
    bg_color = INK if p["bg_dark"] else BONE
    fg_color = WHITE if p["bg_dark"] else INK
    sec_color = BRASS_LIGHT if p["bg_dark"] else BRASS
    muted_color = (180, 185, 195) if p["bg_dark"] else SLATE
    border_color = (45, 42, 38) if p["bg_dark"] else (220, 214, 202)

    img = Image.new("RGB", (W, H), bg_color)
    draw = ImageDraw.Draw(img)

    # Outer decorative luxury border
    draw.rectangle([40, 40, W - 40, H - 40], outline=border_color, width=2)
    draw.rectangle([52, 52, W - 52, H - 52], outline=sec_color, width=1)

    # Top Header line
    draw.line([(80, 140), (W - 80, 140)], fill=border_color, width=1)
    
    # Header text
    draw.text((80, 95), "PROPNEXUS · PRIVATE CLIENT DOSSIER", fill=sec_color)
    draw.text((W - 220, 95), f"PAGE {p['page_num']} OF 07", fill=muted_color)

    # Center editorial graphic layout
    if p["bg_dark"]:
        # Dark cover style
        draw.rectangle([100, 220, W - 100, 800], outline=border_color, fill=(28, 25, 21))
        # Gold accent geometric diamond
        cx, cy = W // 2, 510
        draw.polygon([(cx, cy - 80), (cx + 80, cy), (cx, cy + 80), (cx - 80, cy)], outline=BRASS, fill=(40, 35, 28))
        draw.line([(100, 510), (cx - 100, 510)], fill=BRASS, width=1)
        draw.line([(cx + 100, 510), (W - 100, 510)], fill=BRASS, width=1)
        
        # Center title
        draw.text((cx - 120, cy + 120), "P R O P N E X U S", fill=WHITE)
        draw.text((cx - 140, cy + 150), p["accent"], fill=BRASS_LIGHT)

        # Main typography lower half
        draw.text((100, 900), p["label"], fill=BRASS)
        draw.text((100, 960), p["title"], fill=WHITE)
        draw.text((100, 1040), p["subtitle"], fill=muted_color)

        # Editorial bullet details
        draw.line([(100, 1140), (W - 100, 1140)], fill=border_color, width=1)
        draw.text((100, 1180), "01  VERIFIED TITLES & SPATIAL TOURS", fill=WHITE)
        draw.text((100, 1240), "02  CHANDIGARH · TRI-CITY · MUMBAI · BENGALURU", fill=WHITE)
        draw.text((100, 1300), "03  CONFIDENTIAL CONCIERGE TRANSACTIONS", fill=WHITE)
    else:
        # Light editorial layout
        draw.rectangle([100, 200, W - 100, 750], fill=(238, 233, 222), outline=border_color)
        
        # Architectural grid motif
        for i in range(1, 4):
            x = 100 + i * ((W - 200) // 4)
            draw.line([(x, 200), (x, 750)], fill=border_color, width=1)
        draw.line([(100, 475), (W - 100, 475)], fill=border_color, width=1)

        draw.text((140, 240), p["label"], fill=BRASS)
        draw.text((140, 290), p["title"], fill=INK)
        draw.text((140, 360), p["accent"], fill=SLATE)

        # Lower half editorial columns
        col_w = (W - 260) // 2
        # Col 1
        draw.rectangle([100, 820, 100 + col_w, 1400], fill=BONE_PURE, outline=border_color)
        draw.text((140, 860), "STRATEGIC OVERVIEW", fill=BRASS)
        draw.text((140, 920), p["title"], fill=INK)
        draw.text((140, 980), p["subtitle"], fill=SLATE)
        draw.text((140, 1060), "• Frictionless digital closing protocols", fill=INK)
        draw.text((140, 1120), "• Full legal title audit & RERA compliance", fill=INK)
        draw.text((140, 1180), "• Proprietary local intelligence & pricing data", fill=INK)

        # Col 2
        draw.rectangle([160 + col_w, 820, W - 100, 1400], fill=BONE_PURE, outline=border_color)
        draw.text((200 + col_w, 860), "MARKET HIGHLIGHTS", fill=RUST)
        draw.text((200 + col_w, 920), "INDIA TROPHY ASSETS 2026", fill=INK)
        draw.text((200 + col_w, 980), "Priced transparently in Lakh and Crore.", fill=SLATE)
        draw.text((200 + col_w, 1060), "• Sector 17 & Eco-City Chandigarh", fill=INK)
        draw.text((200 + col_w, 1120), "• Bandra West Waterfront Mumbai", fill=INK)
        draw.text((200 + col_w, 1180), "• Golf Course Road Gurugram", fill=INK)

    # Footer line
    draw.line([(80, H - 140), (W - 80, H - 140)], fill=border_color, width=1)
    draw.text((80, H - 105), "PROPNEXUS INDIA PVT. LTD. · RERA PBRERA-SAS80-PR0942", fill=muted_color)
    draw.text((W - 280, H - 105), "CONFIDENTIAL BROCHURE", fill=sec_color)

    output_path = os.path.join(r"c:\Users\ishit\Downloads\Real Estate", p["filename"])
    img.save(output_path, "JPEG", quality=92)
    images.append(img)
    print(f"Created {p['filename']}")

# Save as propnexus-brochure.pdf
pdf_path = os.path.join(r"c:\Users\ishit\Downloads\Real Estate", "propnexus-brochure.pdf")
if images:
    images[0].save(pdf_path, "PDF", resolution=150.0, save_all=True, append_images=images[1:])
    print(f"Created {pdf_path}")
