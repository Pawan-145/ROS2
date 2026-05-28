import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64

class number_publisher(Node):
    def __init__(self):
        super().__init__("number_publisher")
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)
        self.number_  = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value

        self.publisher_ = self.create_publisher(Int64,"number",10)
        self.timer_ = self.create_timer(self.timer_period_,self.publish_news)
        self.get_logger().info("Number publisher started")

    def publish_news(self):
        msg = Int64()
        msg.data = self.number_ 
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = number_publisher()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()

