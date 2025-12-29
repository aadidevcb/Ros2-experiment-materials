import rclpy
import threading
import tkinter as tk
from geometry_msgs.msg import Twist
from rclpy.node import Node

class Gui(Node):
    def __init__(self):
        super().__init__("turtle_control")
        self.root=tk.Tk()
        self.publisher=self.create_publisher(Twist,'/turtle1/cmd_vel',10)
        self.root.title('Control Turtle')
        button_l=tk.Button(self.root,text='left',command=self.moveleft).pack()
        button_2=tk.Button(self.root,text='right',command=self.moveright).pack()
        button_3=tk.Button(self.root,text='up',command=self.moveup).pack()
        button_4=tk.Button(self.root,text='down',command=self.movedown).pack()
    
    def moveup(self):
        msg = Twist()
        msg.linear.x = 2.0
        self.publisher.publish(msg)

    def movedown(self):
        msg = Twist()
        msg.linear.x = -2.0
        self.publisher.publish(msg)

    def moveleft(self):
        msg = Twist()
        msg.angular.z = 2.0
        self.publisher.publish(msg)

    def moveright(self):
        msg = Twist()
        msg.angular.z = -2.0
        self.publisher.publish(msg)

    def stop(self):
        msg = Twist()
        self.publisher.publish(msg)

    def run(self):
        self.root.mainloop()


def main():
    rclpy.init()
    gui = Gui()

    ros_thread = threading.Thread(
        target=rclpy.spin,
        args=(gui,),
        daemon=True
    )
    ros_thread.start()

    gui.run()

    gui.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
