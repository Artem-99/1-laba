from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

products = {
    1:
        {
            'name': 'HONOR Magic7 Pro',
            'price': '89 999 ₽',
            'image': 'https://cdn1.ozone.ru/s3/multimedia-1-j/c600/7263346015.jpg',
            'description': 'HONOR Magic 7 Pro в классическом чёрном цвете — это воплощение производительности и инноваций. Благодаря 16 ГБ оперативной памяти и 1 ТБ встроенной памяти,'
                           'вы получаете неограниченное пространство для приложений, фото, видео и работы с тяжёлыми файлами. OLED-дисплей 6.8" с яркостью до 5000 нит и частотой 120 Гц '
                           'обеспечивает невероятную чёткость и плавность. Смартфон оснащён мощной системой из трёх камер с поддержкой 4K-видео и интеллектуальными функции съёмки.',
            'specs': 'MagicOS 9.0 на базе Android 15\n'
                     'Wi-Fi, Bluetooth, NFC\n'
                     'Дисплей 6.8", 2800x1280 Pix\n'
                     '4 камеры (до 50 Mpix)\n'
                     '512 ГБ'
        },
    2:
        {
            'name': 'HUAWEI Pura 80 Pro',
            'price': '89 999 ₽',
            'image': 'https://pixel-centre.ru/thumb/2/5RZQ9dYfZ3fmMrSEdBuzlg/625r625/d/eb35698ee7c942c78c64a65a8bb10785.jpg',
            'description': 'HUAWEI Pura 80 Pro — это мощный и стильный смартфон с большим экраном и высоким разрешением. Устройство оснащено ярким и четким OLED дисплеем с диагональю 6,8 дюймов'
                           ' и разрешением 2848x1276 пикселей, который обеспечивает отличное качество изображения и комфортное использование. '
                           'Смартфон работает на базе операционной системы Android 12 с фирменной оболочкой EMUI 15, которая предлагает удобный и интуитивно понятный интерфейс.',
            'specs': 'EMUI 15.0\n'
                     'Wi-Fi, Bluetooth, NFC, поддержка eSIM\n'
                     'Дисплей 6.8", 1276x2848 Pix\n'
                     'Быстрая зарядка HUAWEI SuperCharge (макс. 100 Вт)\n'
                     'Адаптивная частота обновления экрана 120Гц'
        },
    3:
        {
            'name': 'Apple iPhone 16 Pro Max',
            'price': '157 999 ₽',
            'image': 'https://cdn1.ozone.ru/s3/multimedia-1-f/7466795223.jpg',
            'description': 'iPhone 16 Pro Max создан вместе с Apple Intelligence, персональной интеллектуальной системой, которая помогает вам писать, выражать себя и выполнять задачи без усилий. '
                           'Благодаря новаторской защите конфиденциальности вы можете быть уверены, что никто другой не сможет получить доступ к вашим данных — даже Apple. '
                           'Apple Intelligence разработан для защиты вашей конфиденциальности на каждом этапе . Он интегрирован в ядро '
                           'iPhone посредством обработки на устройстве. Поэтому он знает о вашей личной информации, не собирая ее.',
            'specs': 'iOS\n'
                     'Wi-Fi, Bluetooth, NFC, поддержка eSIM\n'
                     'Дисплей 6.9"\n'
                     '4 камеры (до 48 Mpix)\n'
                     '512 ГБ'
        }
}


class Shop(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        routes = {
            '/': self.home,
            '/product': self.product
        }
        if url.path in routes:
            routes[url.path](query=parse_qs(url.query))
        else:
            self.send_error(404)

    def response(self, status_code):
        self.send_response(status_code)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

    def render(self, content):
        self.wfile.write(content.encode('utf-8'))

    def home(self, **kwargs):
        self.response(200)
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Интернет-магазин смартфонов</title>
            <style>
                * {
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }
                body {
                    font-family: system-ui, -apple-system, sans-serif;
                    background: #fafafa;
                    color: #1d1d1f;
                    padding: 40px 20px;
                    line-height: 1.6;
                }
                h1 {
                    font-size: 2rem;
                    font-weight: 600;
                    text-align: center;
                    margin-bottom: 40px;
                    color: #1d1d1f;
                }
                .products {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                    gap: 30px;
                    max-width: 1200px;
                    margin: 0 auto;
                }
                .product-card {
                    background: white;
                    border-radius: 16px;
                    overflow: hidden;
                    transition: transform 0.2s ease;
                    text-align: center;
                    padding: 24px 20px 20px;
                }
                .product-card:hover {
                    transform: scale(1.02);
                }
                .product-image {
                    width: 100%;
                    height: 240px;
                    object-fit: contain;
                    background: #fff;
                    padding: 20px;
                    margin-bottom: 20px;
                }
                .product-name {
                    font-size: 1.25rem;
                    font-weight: 600;
                    margin-bottom: 8px;
                }
                .product-price {
                    color: #e74c3c;
                    font-size: 1.5rem;
                    font-weight: 700;
                    margin-bottom: 20px;
                }
                .product-link {
                    display: inline-block;
                    background: #007aff;
                    color: white;
                    padding: 10px 24px;
                    border-radius: 30px;
                    text-decoration: none;
                    font-weight: 500;
                    transition: background 0.2s;
                }
                .product-link:hover {
                    background: #0051a8;
                }
            </style>
        </head>
        <body>
            <h1>Магазин смартфонов</h1>
            <div class="products">
        """

        for id, product in products.items():
            html += f"""
                <div class="product-card">
                    <img src="{product['image']}" alt="{product['name']}" class="product-image">
                    <div class="product-name">{product['name']}</div>
                    <div class="product-price">{product['price']}</div>
                    <a class="product-link" href="/product?id={id}">Подробнее</a>
                </div>
            """

        html += """
            </div>
        </body>
        </html>
        """
        self.render(html)

    def product(self, **kwargs):
        query = kwargs.get('query', {})
        product_id = int(query.get('id', [0])[0])

        if product_id not in products:
            self.send_error(404)
            return

        product = products[product_id]
        self.response(200)

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>{product['name']}</title>
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}
                body {{
                    font-family: system-ui, -apple-system, sans-serif;
                    background: #fafafa;
                    color: #1d1d1f;
                    padding: 40px 20px;
                    line-height: 1.6;
                }}
                .container {{
                    max-width: 800px;
                    margin: 0 auto;
                }}
                .header {{
                    display: flex;
                    align-items: center;
                    margin-bottom: 40px;
                }}
                .back-link {{
                    display: inline-flex;
                    align-items: center;
                    background: #f5f5f7;
                    color: #1d1d1f;
                    padding: 8px 16px;
                    border-radius: 20px;
                    text-decoration: none;
                    font-weight: 500;
                    transition: background 0.2s;
                }}
                .back-link:hover {{
                    background: #e2e2e7;
                }}
                .back-link svg {{
                    margin-right: 8px;
                }}
                .product-image {{
                    width: 100%;
                    max-height: 400px;
                    object-fit: contain;
                    background: white;
                    padding: 30px;
                    border-radius: 16px;
                    margin-bottom: 30px;
                }}
                .product-name {{
                    font-size: 2rem;
                    font-weight: 600;
                    margin-bottom: 16px;
                    text-align: center;
                }}
                .product-price {{
                    color: #e74c3c;
                    font-size: 2rem;
                    font-weight: 700;
                    text-align: center;
                    margin-bottom: 40px;
                }}
                .section {{
                    background: white;
                    padding: 24px;
                    border-radius: 16px;
                    margin-bottom: 30px;
                }}
                .section-title {{
                    font-size: 1.25rem;
                    font-weight: 600;
                    margin-bottom: 16px;
                    color: #1d1d1f;
                }}
                .specs {{
                    white-space: pre-line;
                    line-height: 1.8;
                    font-family: monospace;
                    padding: 12px;
                    background: #f5f5f7;
                    border-radius: 8px;
                }}
                .description {{
                    text-align: justify;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <a class="back-link" href="/">
                        <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                            <path d="M10 12L6 8L10 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Назад
                    </a>
                </div>

                <img src="{product['image']}" alt="{product['name']}" class="product-image">
                <div class="product-name">{product['name']}</div>
                <div class="product-price">{product['price']}</div>

                <div class="section">
                    <div class="section-title">Описание</div>
                    <div class="description">{product['description']}</div>
                </div>

                <div class="section">
                    <div class="section-title">Характеристики</div>
                    <div class="specs">{product['specs']}</div>
                </div>
            </div>
        </body>
        </html>
        """
        self.render(html)


if __name__ == '__main__':
    server = HTTPServer(('localhost', 8000), Shop)
    print('Сервер запущен на http://localhost:8000')
    server.serve_forever()