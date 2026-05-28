#!usr/bin/env python3

import rclpy
from rclpy.node import Node


class Mynode(Node):

    def __init__(self):
        super().__init__("OOP_node")
        self.counter_ = 0
        self.get_logger().info("start")
        self.create_timer(1.0,self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("Hello OOP node is here" + str(self.counter_))
        self.counter_ += 1



def main(args=None):
    rclpy.init(args=args)
    # node = Node("OOP_node")
    # node.get_logger().info("Hello OOP node here")
    node = Mynode()  
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()