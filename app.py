from flask import Flask, render_template, request
from PIL import Image
import os

app = Flask(__name__)

# Генерация объединенного изображения
def generate_captcha():
    images_path = "static/images"
    captcha_path = "static/captcha.png"
    
    # Проверяем наличие изображений
    image_files = [f"image{i}.png" for i in range(1, 5)]
    full_paths = [os.path.join(images_path, f) for f in image_files]
    
    if not all(os.path.exists(p) for p in full_paths):
        raise FileNotFoundError("Не хватает изображений в папке static/images!")
    
    # Объединяем изображения горизонтально
    images = [Image.open(p) for p in full_paths]
    total_width = sum(img.width for img in images)
    max_height = max(img.height for img in images)
    
    combined = Image.new("RGB", (total_width, max_height), (255, 255, 255))
    x_offset = 0
    
    for img in images:
        combined.paste(img, (x_offset, 0))
        x_offset += img.width
    
    combined.save(captcha_path)
    print(f"CAPTCHA сгенерирована: {captcha_path}")

@app.route('/', methods=['GET', 'POST'])
def captcha():
    try:
        generate_captcha()  # Генерируем изображение при каждом запросе
    except Exception as e:
        return f"❌ Ошибка генерации CAPTCHA: {str(e)}", 500

    if request.method == 'POST':
        user_input = request.form.get('sequence', '').strip()
        if user_input == '1234':
            return "<h1 style='color: green;'>✅ CAPTCHA пройдена! Добро пожаловать!</h1>"
        else:
            return "<h1 style='color: red;'>❌ Неверная последовательность. Попробуйте снова.</h1>"

    return render_template('captcha.html')

if __name__ == '__main__':
    app.run(debug=True)