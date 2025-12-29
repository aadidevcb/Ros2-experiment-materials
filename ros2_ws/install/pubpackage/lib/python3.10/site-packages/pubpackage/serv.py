import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Server(Node):
    def __init__(self):
        super().__init__("servernode")
        print("🔥 SERVER INIT CALLED 🔥", flush=True)
        self.srv= self.create_service(AddTwoInts,"addition",self.add)
    def add(self,req,res):
        self.get_logger().info(f"a: {req.a}\n b: {req.b}")
        res.sum=req.a+req.b
        return res

def main():
    rclpy.init(args=None)
    s=Server()
    rclpy.spin(s)


if __name__=='__main__':
    main()
