import rclpy
from rclpy.node import Node
from example_interfaces.msg._int64 import Int64   
from example_interfaces.srv import SetBool

class NumberCounter(Node):

    def __init__(self):
        super().__init__("number_counter")

        self.counter_ = 0

        # Subscriber
        self.subscriber_ = self.create_subscription(
            Int64,
            "number",
            self.callbackrobot,
            10
        )
    

        # Publisher
        self.publisher_ = self.create_publisher(
            Int64,
            "number_count",
            10
        )
        self.service_ = self.create_service(SetBool,"reset_counter",self.callback_check_bool)
        self.get_logger().info("Number counter has been started")


    def callbackrobot(self, msg: Int64):
        # Log received data
        # self.get_logger().info(str(msg.data))
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_

        self.publisher_.publish(new_msg)

    def callback_check_bool(self, request: SetBool.Request, response: SetBool.Response):
        if request.data:
            self.counter_  = 0
            response.success = True
            response.message = "Counter reset done"

        else:
            response.success = False
            response.message = "Counter reset not done"

        return response
            
       


def main(args=None):
    rclpy.init(args=args)
    node  = NumberCounter()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()