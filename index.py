from src import init_app

configuration = {}
app = init_app(configuration)

if __name__ == '__main__':
    app.run()