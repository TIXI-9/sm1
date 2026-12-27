import random
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Dht11ReplayNode(Node):
    def __init__(self):
        super().__init__("stud_vasylchyk_esp32")
        self.declare_parameter("last_temp_c", 22.0)
        self.declare_parameter("tolerance_c", 1.0)
        self.declare_parameter("period_s", 2.0)

        self.pub_temp = self.create_publisher(
            Float32, "/stud_vasylchyk/temperature/celsius", 10
        )
        period = float(self.get_parameter("period_s").value)
        self.timer = self.create_timer(period, self._publish)

    def _publish(self):
        base = float(self.get_parameter("last_temp_c").value)
        tol = float(self.get_parameter("tolerance_c").value)

        msg = Float32()
        msg.data = round(base + random.uniform(-tol, tol), 2)
        self.pub_temp.publish(msg)
        self.get_logger().info(f"Published: {msg.data:.2f} C (ref={base:.2f} +- {tol:.1f})")


def main():
    rclpy.init()
    node = Dht11ReplayNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
