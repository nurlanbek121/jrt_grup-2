import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Register a font that supports Cyrillic (DejaVuSans or Arial if available on Windows)
font_path = "C:\\Windows\\Fonts\\arial.ttf"
if os.path.exists(font_path):
    pdfmetrics.registerFont(TTFont('Arial', font_path))
    font_name = 'Arial'
else:
    font_name = 'Helvetica'

pdf_filename = "Telegram_Bot_Instruction.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=letter,
                        rightMargin=40, leftMargin=40,
                        topMargin=40, bottomMargin=40)

styles = getSampleStyleSheet()

# Create custom styles
title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Heading1'],
    fontName=font_name,
    fontSize=20,
    leading=24,
    textColor=colors.HexColor('#1a5276'),
    alignment=1, # Center
    spaceAfter=15
)

heading_style = ParagraphStyle(
    'SectionHeading',
    parent=styles['Heading2'],
    fontName=font_name,
    fontSize=14,
    leading=18,
    textColor=colors.HexColor('#2874a6'),
    spaceBefore=12,
    spaceAfter=6
)

body_style = ParagraphStyle(
    'BodyTextCustom',
    parent=styles['Normal'],
    fontName=font_name,
    fontSize=10,
    leading=15,
    textColor=colors.HexColor('#2c3e50'),
    spaceAfter=6
)

code_style = ParagraphStyle(
    'CodeStyle',
    parent=styles['Normal'],
    fontName=font_name,
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#1b4f72'),
    backColor=colors.HexColor('#ebf5fb'),
    borderColor=colors.HexColor('#aed6f1'),
    borderWidth=1,
    borderPadding=6,
    spaceBefore=4,
    spaceAfter=8,
    borderRadius=4
)

story = []

story.append(Paragraph("Telegram Тест Ботту Render Серверине Жаштыруу Жана Телефондон Башкаруу Нускамасы", title_style))
story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2980b9'), spaceAfter=15))

story.append(Paragraph("Киришүү", heading_style))
story.append(Paragraph("Бул нускама тест алуучу Telegram ботуңузду акысыз Render.com серверине жайгаштырып, компьютериңиз өчүк турганда да күнү-түнү (24/7) иштешин камсыз кылуу жана аны телефондон башкаруу жолдорун түшүндүрөт.", body_style))

story.append(Paragraph("1-кадам: GitHub'га кодду жүктөө", heading_style))
story.append(Paragraph("Render серверлери кодду GitHub аркылуу окуйт. Андыктан төмөнкү кадамдарды жасаңыз:", body_style))
story.append(Paragraph("1. GitHub.com сайтына кирип катталыңыз же өз аккаунтуңузга кириңиз.", body_style))
story.append(Paragraph("2. Жогорку оң бурчтагы '+' белгисин басып, 'New repository' тандаңыз.", body_style))
story.append(Paragraph("3. Репозиторийдин атын жазыңыз (мисалы: <b>school-test-bot</b>), Public (көпчүлүккө ачык) кылып тандап, 'Create repository' баскычын басыңыз.", body_style))
story.append(Paragraph("4. Долбоор папкаңыздагы 3 файлды (<font name='Courier'>bot.py</font>, <font name='Courier'>questions.json</font>, <font name='Courier'>requirements.txt</font>) ошол GitHub репозиторийине жүктөп бериңиз.", body_style))
story.append(Paragraph("<i>Эскертүү: .env файлын эч качан GitHub'га жүктөбөңүз, анткени токениңиз кооптуу абал болуп калат!</i>", body_style))

story.append(Paragraph("2-кадам: Render.com сайтында катталуу", heading_style))
story.append(Paragraph("1. Render.com сайтына кирип, 'Get Started for Free' баскычын басыңыз.", body_style))
story.append(Paragraph("2. Өзүңүздүн GitHub аккаунтуңуз аркылуу кириңиз (Sign in with GitHub).", body_style))

story.append(Paragraph("3-кадам: Жаңы Сервер (Background Worker) түзүү", heading_style))
story.append(Paragraph("1. Render панелиндеги жогорку оң бурчтан 'New +' баскычын басып, 'Background Worker' тандаңыз.", body_style))
story.append(Paragraph("2. Өзүңүз түзүп чыккан GitHub репозиторийин (<font name='Courier'>school-test-bot</font>) таап, 'Connect' баскычын басыңыз.", body_style))
story.append(Paragraph("3. Орнотуу барагында төмөнкү маалыматтарды толтуруңуз:", body_style))
story.append(Paragraph("• <b>Name:</b> school-test-bot (каалаган ат)<br/>• <b>Region:</b> Жакын жерди тандаңыз (мисалы: Frankfurt)<br/>• <b>Branch:</b> main (же master)<br/>• <b>Runtime:</b> Python 3<br/>• <b>Build Command:</b> pip install -r requirements.txt<br/>• <b>Start Command:</b> python bot.py", body_style))
story.append(Paragraph("4. <b>Instance Type</b> бөлүгүнөн <b>Free</b> (акысыз) варианты тандалганын текшериңиз.", body_style))

story.append(Paragraph("4-кадам: Токенди серверге кошуу (.env ордуна)", heading_style))
story.append(Paragraph(".env файлын GitHub'га жүктөбөгөнүбүз үчүн, андагы маалыматтарды Render'дин коопсуз бөлүгүнө жазабыз:", body_style))
story.append(Paragraph("1. Баракты ылдыйраак жылдырып, 'Environment Variables' бөлүгүн табыңыз.", body_style))
story.append(Paragraph("2. 'Add Environment Variable' баскычын басып эки өзгөрмө кошосуз:<br/>- <b>BOT_TOKEN</b> = Боттун токени<br/>- <b>ADMIN_ID</b> = Сиздин Telegram ID номериңиз", body_style))
story.append(Paragraph("3. Эң астындагы 'Create Background Worker' баскычын басыңыз.", body_style))

story.append(Paragraph("Корутунду жана Телефондон Башкаруу", heading_style))
story.append(Paragraph("Бүттü! Render бир мүнөттүн ичинде серверди куруп, ботуңузду ишке киргизет (Live статус чыгат).<br/><br/>Эми компьютериңизди өчүрүп койсоңуз да бот толук иштей берет. Ал эми тесттин суроолорун өзгөрткүңүз келсе, каалаган убакта телефонуңуздан GitHub'га кирип <font name='Courier'>questions.json</font> файлын түз эле телефондон оңдоп койсоңуз болот — сервер автоматтык түрдө жаңыртылат!", body_style))

doc.build(story)
