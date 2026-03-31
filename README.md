from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor
import requests
import os

# ----- API kalitlari -----
TELEGRAM_TOKEN = os.getenv("8684047864:AAE0CKEVqZrtKQU7EAKBx9ejLiyJlgwfUg4")      # Railway Variables ga qo'shing
TMDB_API_KEY = os.getenv("961b8dcef92b13339aaab39d711f6de0")          # Railway Variables ga qo'shing

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)

TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"
TMDB_VIDEO_URL = "https://api.themoviedb.org/3/movie/{id}/videos"

# ----- /start komandasi -----
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("Kino qidirish 🎬", switch_inline_query_current_chat=""))
    await message.answer("Salom! Kino qidirish uchun nomini yozing:", reply_markup=kb)

# ----- Kino qidirish handleri -----
@dp.message_handler()
async def search_movie(message: types.Message):
    query = message.text
    try:
        params = {
            "api_key": TMDB_API_KEY,
            "query": query,
            "language": "en-US"
        }
        response = requests.get(TMDB_SEARCH_URL, params=params).json()
        results = response.get("results")
        if not results:
            await message.answer("Kechirasiz, hech qanday kino topilmadi.")
            return

        movie = results[0]  # Eng birinchi topilgan kino
        title = movie.get("title")
        overview = movie.get("overview", "Tavsif mavjud emas.")
        poster_path = movie.get("poster_path")
        release_date = movie.get("release_date", "Noma'lum")
        rating = movie.get("vote_average", "Noma'lum")
        movie_id = movie.get("id")

        poster_url = TMDB_IMAGE_URL + poster_path if poster_path else None

        # Kino video linklarini olish
        video_response = requests.get(TMDB_VIDEO_URL.format(id=movie_id), params={"api_key": TMDB_API_KEY}).json()
        video_results = video_response.get("results")
        trailer_url = f"https://www.youtube.com/watch?v={video_results[0]['key']}" if video_results else "Link mavjud emas"

        text = f"🎬 **{title}**\n\n" \
               f"📅 Chiqarilgan sana: {release_date}\n" \
               f"⭐ Reyting: {rating}\n\n" \
               f"{overview}\n\n" \
               f"📺 Trailer / Video: {trailer_url}"

        if poster_url:
            await bot.send_photo(message.chat.id, poster_url, caption=text, parse_mode="Markdown")
        else:
            await message.answer(text, parse_mode="Markdown")

    except Exception as e:
        await message.answer(f"Xatolik yuz berdi: {e}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
