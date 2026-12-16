from server import RedisServer

def main():
    server = RedisServer()

    try:
        server.start()

    except KeyboardInterrupt:
        print("\n Shuting down server...")
        server.stop()
    
if __name__ == '__main__':
    main()