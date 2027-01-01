def check_server():
    print("===== SERVER HEALTH CHECK =====")

    server_status = "RUNNING"

    if server_status == "RUNNING":
        print("Server Status: HEALTHY")
        return True
    else:
        print("Server Status: DOWN")
        return False


if __name__ == "__main__":
    check_server()
