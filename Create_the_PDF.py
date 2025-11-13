from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet

# Create PDF
pdf_path = "/mnt/data/15_day_budget_japan_trip.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter)
styles = getSampleStyleSheet()
story = []

# Title
story.append(Paragraph("🇯🇵 15-Day Budget Trip Across Japan (For 2 People)", styles['Title']))
story.append(Spacer(1, 12))

# Budget info
story.append(Paragraph("<b>Total Budget:</b> 3000 CAD (for 2 people)", styles['Normal']))
story.append(Paragraph("<b>Includes:</b> Transportation, budget hotels, food, and sightseeing", styles['Normal']))
story.append(Spacer(1, 12))

# Day-by-day itinerary summary
itinerary = [
    ("Day 1–2: Tokyo", "Arrive, explore Asakusa, Ueno Park, Akihabara, and Tsukiji Market. Try ramen and sushi at local stalls."),
    ("Day 3–4: Nikko", "Take a JR train from Tokyo (~2 hrs). Visit Nikko Toshogu Shrine and enjoy mountain views."),
    ("Day 5–6: Nagano", "Snow monkeys, Zenko-ji Temple. Try soba noodles (famous here)."),
    ("Day 7–8: Kanazawa", "Kenrokuen Garden, samurai district. Eat seafood donburi at Omicho Market."),
    ("Day 9–10: Kyoto", "Fushimi Inari, Gion, Kiyomizu-dera. Eat matcha desserts and Kyoto-style tofu."),
    ("Day 11–12: Osaka", "Dotonbori street food: takoyaki, okonomiyaki, kushikatsu."),
    ("Day 13: Nara (day trip)", "Visit Todaiji Temple and feed deer in Nara Park."),
    ("Day 14–15: Hiroshima & Miyajima", "Peace Memorial Park, ferry to Miyajima, eat oysters and okonomiyaki (Hiroshima-style). Return to Tokyo by Shinkansen overnight bus/train.")
]

for day, desc in itinerary:
    story.append(Paragraph(f"<b>{day}</b>: {desc}", styles['Normal']))
    story.append(Spacer(1, 8))

story.append(PageBreak())

# Budget breakdown
story.append(Paragraph("💰 <b>Estimated Budget Breakdown (for 2 people)</b>", styles['Heading2']))
story.append(Paragraph("""
<b>JR Pass:</b> 14-day pass – approx. 900 CAD<br/>
<b>Accommodation:</b> ~100 CAD/night × 14 nights = 1400 CAD (budget hotels or Airbnb)<br/>
<b>Food:</b> ~50 CAD/day × 15 = 750 CAD<br/>
<b>Total:</b> ≈ 3050 CAD
""", styles['Normal']))
story.append(Spacer(1, 12))

story.append(Paragraph("💡 Tips:", styles['Heading2']))
story.append(Paragraph("""
- Buy a JR Pass before arriving in Japan (huge savings).<br/>
- Stay in business hotels or capsule hotels for budget options.<br/>
- Eat local: convenience store bento, ramen shops, and street food.<br/>
- Use IC cards (Suica/Pasmo) for local travel.<br/>
- Carry cash for small towns.
""", styles['Normal']))
story.append(PageBreak())

# Map (placeholder text — real map requires image generation or URL)
story.append(Paragraph("🗺️ Suggested Travel Route Map", styles['Heading2']))
story.append(Paragraph("""
Tokyo → Nikko → Nagano → Kanazawa → Kyoto → Osaka → Nara → Hiroshima → Tokyo
""", styles['Normal']))
story.append(Spacer(1, 12))

# Done
doc.build(story)

pdf_path
