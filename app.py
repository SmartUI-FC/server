from src import init_app

configuration = {'CCORS_HEADERS': 'Content-Type'}
app = init_app(configuration)

if __name__ == '__main__':
    app.run()