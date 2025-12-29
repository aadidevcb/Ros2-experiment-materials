import rclpy
from rclpy.node import Node
import sys
from example_interfaces.srv import AddTwoInts


class Client(Node):
    def __init__(self):
        super().__init__("clientnode")
        self.client= self.create_client(AddTwoInts,"addition")
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("waiting for connection")
        self.req=AddTwoInts.Request()
    def sendReq(self,a,b):
        self.req.a=a
        self.req.b=b
        return self.client.call_async(self.req)
def main():
    rclpy.init()
    client =Client()
    future=client.sendReq(int(sys.argv[1]),int(sys.argv[2]))
    rclpy.spin_until_future_complete(client,future)
    response=future.result()
    client.get_logger().info(f"{sys.argv[1]} + {sys.argv[2]} = {response.sum}")
