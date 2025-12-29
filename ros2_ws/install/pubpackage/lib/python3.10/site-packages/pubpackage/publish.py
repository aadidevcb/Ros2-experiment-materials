import rclpy
from std_msgs.msg import String
from rclpy.node import Node
class Publish(Node):
    def __init__(self):
        super().__init__("publisher")
        self.publisher=self.create_publisher(String,'publi',10)
        self.timer=self.create_timer(0.5,self.callback)
        self.i=0

    def callback(self):
        msg=String()
        msg.data="Hi %d" % self.i
        self.i+=1
        self.publisher.publish(msg)
        self.get_logger().info('printing msg: "%s" to publi' % msg.data)


def main():
    rclpy.init(args=None)
    s= Publish()
    rclpy.spin(s)
if __name__ == '__main__':
    main()
