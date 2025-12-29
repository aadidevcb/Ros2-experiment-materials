import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subs(Node):
    def __init__(self):
        super().__init__("subscriber")
        self.subsc=self.create_subscription(String,'publi',self.callback,10)
        
    def callback(self,msg):
        self.get_logger().info('I herad "%s"' % msg.data)

def main():
    rclpy.init(args=None)
    subss=Subs()
    rclpy.spin(subss)

if __name__ == '__main__':
    main()

