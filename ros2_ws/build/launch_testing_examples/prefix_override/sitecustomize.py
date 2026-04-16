import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/kszeto/Documents/Projects/amr-roomba/ros2_ws/install/launch_testing_examples'
