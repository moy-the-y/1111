from multiprocessing.connection import Client


class Connection:
    def __init__(self) -> None:
        self.addr = ("127.0.0.1", 6000)
        self.auth = b'abc'
        self.conn = None

        # try establish
        self.conn = Client(self.addr, authkey=self.auth)

    def recv_frame(self):
        return self.conn.recv().get("frame")

    def send_new_direction(self, new_dir):
        self.conn.send({'new_direction': new_dir})

    def recv_state(self):
        return self.conn.recv()

    def recv_all_sent_signal(self):
        self.conn.recv()

    #
    def send(self, new_dir):
        self.conn.send({
            "new_dir": new_dir
        })

    def receive(self):
        return self.conn.recv()
