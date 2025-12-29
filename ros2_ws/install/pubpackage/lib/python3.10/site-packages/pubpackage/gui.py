from tkinter import font
import rclpy
from rclpy.node import Node
import tkinter as tk
from tkinter import ttk
from std_msgs.msg import String

class Publish(Node):
    def __init__(self):
        super().__init__("pusblisher")
        self.publish = self.create_publisher(String,'send',10)
        self.subscribe= self.create_subscription(String,'send',self.callback,10)
        self.latest_mes="No message Yet"

        self.root=tk.Tk()
        self.root.title("Message Sender")
        self.label=ttk.Label(self.root,font=("Arial", 19),text=self.latest_mes)
        self.label.pack(pady=20)
        self.button=ttk.Button(self.root,text="Send",command=self.send_mes)
        self.button.pack(padx=10)
        self.i=0
        self.root.after(100,self.update)
        self.root.after(50,self.ros_spin)
        self.root.mainloop()

    def send_mes(self):
        msg=String()
        msg.data=f"message from user hellooooo{self.i}"
        self.publish.publish(msg)
        self.i+=1

    def callback(self,msg):
        self.latest_mes=msg.data
    def update(self):
        self.label.config(text=f"Recieved {self.latest_mes}")
        self.root.after(100,self.update)
    def ros_spin(self):
        rclpy.spin_once(self,timeout_sec=0)
        self.root.after(50,self.ros_spin)
def main():
    rclpy.init()
    node=Publish()
    rclpy.shutdown()

if __name__=='__main__':
        main()
