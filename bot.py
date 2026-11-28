import qrcode
import os
import asyncio
import io
from google import genai
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# --- CONFIGURATION ---
BOT_TOKEN = "9230394162:AAHXTi_M28twXE2LG6Xs05vYBjo4a4wq6cY" 
UPI_ID = "mkssnmoddalai@fam"       
NAME = "MKSSN"                     
ADMIN_ID = 8835911870               
SUPPORT_LINK = "https://t.me/click2click1" 

# AI CONFIG (Nayi google-genai library ke liye)
AI_API_KEY = "AQ.Ab8RN6KNWFYedJhKkB8XqUMoclrZsmgD3QDw40-Sz-bpVQ4Ie"
client = genai.Client(api_key=AI_API_KEY)

# --- AUTO QR CODE GENERATOR ---
def generate_qr(amount, user_id, panel_name):
    upi_url = f"upi://pay?pa={UPI_ID}&pn={NAME}&am={amount}&cu=INR&tn={panel_name}"
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(upi_url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    file_path = f"qr_{user_id}.png"
    img.save(file_path)
    return file_path

# --- MAIN START MENU ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    text = (
        f"⚡ **MKSSN PREMIUM STORE** ⚡\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👑 **Welcome, {user_name}**\n"
        f"➤ India's Most Trusted Panel Shop\n"
        f"➤ 100% Safe & Instant Delivery\n\n"
        f"🤖 *Tip: Aap mujhse kuch bhi pooch sakte hain ya image generate karwa sakte hain.*\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"▀▄▀▄ FF MKSSN F92 ▄▀▄▀"
    )
    keyboard = [
        [InlineKeyboardButton("🛒 SHOP NOW 🛒", callback_data='shop_now')],
        [
            InlineKeyboardButton("👤 PROFILE", callback_data='profile'),
            InlineKeyboardButton("✅ CHECK PROOF", callback_data='check_verify')
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.message:
        await update.message.reply_text(text, reply_markup=reply_markup, parse_mode='Markdown')
    else:
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- SHOP MENU ---
async def shop_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = (
        "┏━━━━━━━━━━━━━━━━━━┓\n"
        "   🛍️ **SELECT CATEGORY**   \n"
        "┗━━━━━━━━━━━━━━━━━━┛\n\n"
        "Niche se apna panel select karein:"
    )
    keyboard = [
        [InlineKeyboardButton("📱 ANDROID NON-ROOT", callback_data='non_root')],
        [InlineKeyboardButton("⚙️ ANDROID ROOT", callback_data='root')],
        [InlineKeyboardButton("🔙 BACK", callback_data='back_start')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- NON ROOT PANEL LIST ---
async def non_root_panels(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = (
        "┏━━━━━━━━━━━━━━━━━━┓\n"
        "  📱 **NON-ROOT PANELS**  \n"
        "┗━━━━━━━━━━━━━━━━━━┛\n\n"
        "Apna panel choose karein:"
    )
    keyboard = [
        [InlineKeyboardButton("🔫 X REG Non Root", callback_data='panel_xreg')],
        [InlineKeyboardButton("🛡️ BR Mod Non Root", callback_data='panel_brmod')],
        [InlineKeyboardButton("⚡ Rezzx Non Root", callback_data='panel_rezzx')],
        [InlineKeyboardButton("💧 Drip Client", callback_data='panel_drip')],
        [InlineKeyboardButton("🔙 BACK", callback_data='shop_now')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- ROOT PANEL LIST ---
async def root_panels(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = (
        "┏━━━━━━━━━━━━━━━━━━┓\n"
        "  ⚙️ **ROOT PANELS**  \n"
        "┗━━━━━━━━━━━━━━━━━━┛\n\n"
        "Apna panel choose karein:"
    )
    keyboard = [
        [InlineKeyboardButton("🔫 X REG Root", callback_data='panel_root_xreg')],
        [InlineKeyboardButton("🛡️ BR Mod Root", callback_data='panel_root_brmod')],
        [InlineKeyboardButton("🔙 BACK", callback_data='shop_now')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- PANEL DETAILS & PLANS ---
async def panel_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == 'panel_xreg':
        text = (
            "┏━━━━━━━━━━━━━━━━━━┓\n"
            "  🔫 **X REG NON-ROOT**  \n"
            "┗━━━━━━━━━━━━━━━━━━┛\n\n"
            "📊 **PLANS & PRICING :**\n"
            "➔ ⏱️ 1 HOURS : ₹13.00\n"
            "➔ ⏱️ 6 HOURS : ₹32.00\n"
            "➔ ⏱️ 12 HOURS : ₹55.00\n"
            "➔ ⏱️ 1 DAYS : ₹87.00\n"
            "➔ ⏱️ 3 DAYS : ₹120.00\n"
            "➔ ⏱️ 7 DAYS : ₹300.00\n"
            "➔ ⏱️ 30 DAYS : ₹630.00\n\n"
            "✅ *Stock: In Stock*"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 HOURS - ₹13", callback_data='pay_13_XREG')],
            [InlineKeyboardButton("🛒 Buy 6 HOURS - ₹32", callback_data='pay_32_XREG')],
            [InlineKeyboardButton("🛒 Buy 12 HOURS - ₹55", callback_data='pay_55_XREG')],
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹87", callback_data='pay_87_XREG')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹120", callback_data='pay_120_XREG')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹300", callback_data='pay_300_XREG')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹630", callback_data='pay_630_XREG')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
    elif data == 'panel_brmod':
        text = (
            "┏━━━━━━━━━━━━━━━━━━┓\n"
            "  🛡️ **BR MOD NON-ROOT**  \n"
            "┗━━━━━━━━━━━━━━━━━━┛\n\n"
            "📊 **PLANS & PRICING :**\n"
            "➔ ⏱️ 1 DAYS : ₹60.00\n"
            "➔ ⏱️ 10 DAYS : ₹350.00\n"
            "➔ ⏱️ 30 DAYS : ₹720.00\n\n"
            "✅ *Stock: In Stock*"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹60", callback_data='pay_60_BR')],
            [InlineKeyboardButton("🛒 Buy 10 DAYS - ₹350", callback_data='pay_350_BR')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹720", callback_data='pay_720_BR')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
    elif data == 'panel_rezzx':
        text = (
            "┏━━━━━━━━━━━━━━━━━━┓\n"
            "  ⚡ **REZZX NON-ROOT**  \n"
            "┗━━━━━━━━━━━━━━━━━━┛\n\n"
            "📊 **PLANS & PRICING :**\n"
            "➔ ⏱️ 1 HOURS : ₹10.00\n"
            "➔ ⏱️ 2 HOURS : ₹15.00\n"
            "➔ ⏱️ 3 HOURS : ₹22.00\n"
            "➔ ⏱️ 6 HOURS : ₹32.00\n"
            "➔ ⏱️ 12 HOURS : ₹50.00\n"
            "➔ ⏱️ 1 DAYS : ₹65.00\n"
            "➔ ⏱️ 3 DAYS : ₹110.00\n"
            "➔ ⏱️ 7 DAYS : ₹300.00\n"
            "➔ ⏱️ 10 DAYS : ₹350.00\n\n"
            "✅ *Stock: In Stock*"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 HOURS - ₹10", callback_data='pay_10_REZ')],
            [InlineKeyboardButton("🛒 Buy 2 HOURS - ₹15", callback_data='pay_15_REZ')],
            [InlineKeyboardButton("🛒 Buy 3 HOURS - ₹22", callback_data='pay_22_REZ')],
            [InlineKeyboardButton("🛒 Buy 6 HOURS - ₹32", callback_data='pay_32_REZ')],
            [InlineKeyboardButton("🛒 Buy 12 HOURS - ₹50", callback_data='pay_50_REZ')],
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹65", callback_data='pay_65_REZ')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹110", callback_data='pay_110_REZ')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹300", callback_data='pay_300_REZ')],
            [InlineKeyboardButton("🛒 Buy 10 DAYS - ₹350", callback_data='pay_350_REZ')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
    elif data == 'panel_drip':
        text = (
            "┏━━━━━━━━━━━━━━━━━━┓\n"
            "  💧 **DRIP CLIENT**  \n"
            "┗━━━━━━━━━━━━━━━━━━┛\n\n"
            "📊 **PLANS & PRICING :**\n"
            "➔ ⏱️ 1 DAYS : ₹64.00\n"
            "➔ ⏱️ 3 DAYS : ₹151.00\n"
            "➔ ⏱️ 7 DAYS : ₹311.00\n"
            "➔ ⏱️ 15 DAYS : ₹444.00\n"
            "➔ ⏱️ 30 DAYS : ₹567.00\n\n"
            "✅ *Stock: In Stock*"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹64", callback_data='pay_64_DRIP')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹151", callback_data='pay_151_DRIP')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹311", callback_data='pay_311_DRIP')],
            [InlineKeyboardButton("🛒 Buy 15 DAYS - ₹444", callback_data='pay_444_DRIP')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹567", callback_data='pay_567_DRIP')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
    else:
        await non_root_panels(update, context)
        return

    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- AUTO QR PAYMENT GENERATOR ---
async def process_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data.split('_')
    amount = data[1]
    panel_name = data[2]
    
    text = (
        f"💳 **PAYMENT GATEWAY**\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📦 **Item:** {panel_name} Panel\n"
        f"💰 **Amount:** ₹{amount}.00 INR\n"
        f"📌 **UPI ID:** `{UPI_ID}`\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"⬇️ **SCAN QR CODE TO PAY** ⬇️\n\n"
        f"⚠️ *Payment ke baad screenshot 'Check Proof' pe bhejein.*"
    )
    
    qr_file = generate_qr(amount, query.from_user.id, panel_name)
    
    await query.message.delete()
    await query.message.reply_photo(
        photo=open(qr_file, 'rb'),
        caption=text,
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 BACK TO PANEL", callback_data=f'panel_{panel_name.lower()}')]])
    )
    
    os.remove(qr_file)

# --- CHECK VERIFY ---
async def check_verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer("Loading... Admin ko screenshot bhejein.", show_alert=True)
    
    text = (
        "📤 **CHECK PROOF**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "Apna payment screenshot yahan bhejein. Yeh direct Admin ko chala jayega.\n"
        "Admin verify karke aapko panel de dega.\n\n"
        "*(Niche photo attach karke send karein)*"
    )
    keyboard = [[InlineKeyboardButton("🔙 BACK", callback_data='back_start')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
    context.user_data['awaiting_proof'] = True

# --- HANDLE PHOTO (Screenshot) ---
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get('awaiting_proof'):
        user = update.effective_user
        photo = update.message.photo[-1]
        
        try:
            await context.bot.send_photo(
                chat_id=ADMIN_ID,
                photo=photo.file_id,
                caption=f"📸 **New Payment Proof**\n\n👤 User: {user.first_name}\n🆔 ID: `{user.id}`\n🔗 Username: @{user.username if user.username else 'None'}"
            )
            await update.message.reply_text("✅ **Proof Sent!**\nAapka screenshot Admin ko bhej diya gaya hai. Jaldi hi verify hoga!")
        except Exception as e:
            await update.message.reply_text("❌ Admin ko bhejne mein error aaya. Kripya support par contact karein.")
        
        context.user_data['awaiting_proof'] = False
    else:
        await update.message.reply_text("⚠️ Kripya 'CHECK PROOF' button dabakar screenshot bhejein.")

# --- MY PROFILE ---
async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user = query.from_user
    text = (
        f"👤 **MY PROFILE**\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🆔 **ID:** `{user.id}`\n"
        f"📛 **Name:** {user.first_name}\n"
        f"💰 **Balance:** ₹0\n"
        f"🛍️ **Total Orders:** 0\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━"
    )
    keyboard = [[InlineKeyboardButton("🔙 BACK", callback_data='back_start')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- AI CHAT & IMAGE GENERATOR ---
async def ai_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    
    if user_message.startswith('/'):
        return

    # Image generation check
    if "image" in user_message.lower() or "photo" in user_message.lower() or "generate" in user_message.lower():
        await update.message.reply_text("🎨 **AI is generating your image...** Kripya wait karein.")
        try:
            # Nayi library se image generation
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=f"Generate an image of: {user_message}"
            )
            
            # Check if image is in response
            for part in response.candidates[0].content.parts:
                if part.inline_data:
                    await update.message.reply_photo(photo=io.BytesIO(part.inline_data.data), caption="✨ Aapki AI Image Ready Hai!")
                    return
            
            await update.message.reply_text("❌ AI abhi image generate nahi kar paya. Kripya text prompt use karein.")
        except Exception as e:
            await update.message.reply_text(f"⚠️ Image generation error: `{e}`")
    
    # Normal Text Chat
    else:
        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=user_message
            )
            await update.message.reply_text(f"🤖 **AI:**\n{response.text}", parse_mode='Markdown')
        except Exception as e:
            await update.message.reply_text(f"⚠️ AI Error: {e}\n\nKripya thodi der baad try karein.")

# --- BUTTON HANDLER ---
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    
    if data == 'shop_now':
        await shop_menu(update, context)
    elif data == 'non_root':
        await non_root_panels(update, context)
    elif data == 'root':
        await root_panels(update, context)
    elif data == 'profile':
        await profile(update, context)
    elif data == 'check_verify':
        await check_verify(update, context)
    elif data == 'back_start':
        await start(update, context)
    elif data.startswith('panel_'):
        await panel_details(update, context)
    elif data.startswith('pay_'):
        await process_payment(update, context)

# --- MAIN FUNCTION ---
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_chat))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo)) 
    
    print("Premium Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()