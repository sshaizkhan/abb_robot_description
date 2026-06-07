#!/usr/bin/env python3
"""Visualize an ABB robot description in RViz with a joint slider GUI.

Mirrors ur_description/view_ur.launch.py. Select the model via args:

  ros2 launch abb_robot_description view_robot.launch.py
  ros2 launch abb_robot_description view_robot.launch.py \
      description_file:=abb_crb1300_7_14.urdf.xacro prefix:=""
"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    description_package = LaunchConfiguration("description_package")
    description_file = LaunchConfiguration("description_file")
    prefix = LaunchConfiguration("prefix")

    declared_args = [
        DeclareLaunchArgument(
            "description_package",
            default_value="abb_robot_description",
            description="Package with the robot URDF/xacro files.",
        ),
        DeclareLaunchArgument(
            "description_file",
            default_value="abb_crb1300_7_14.urdf.xacro",
            description="Top-level xacro file inside <description_package>/urdf.",
        ),
        DeclareLaunchArgument(
            "prefix",
            default_value="",
            description="Prefix for all link/joint names (multi-robot setups).",
        ),
    ]

    robot_description_content = Command(
        [
            FindExecutable(name="xacro"),
            " ",
            PathJoinSubstitution(
                [FindPackageShare(description_package), "urdf", description_file]
            ),
            " ",
            "prefix:=",
            prefix,
        ]
    )
    robot_description = {"robot_description": robot_description_content}

    rviz_config = PathJoinSubstitution(
        [FindPackageShare(description_package), "rviz", "view_robot.rviz"]
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description],
    )

    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        output="screen",
    )

    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        arguments=["-d", rviz_config],
    )

    return LaunchDescription(
        declared_args
        + [robot_state_publisher, joint_state_publisher_gui, rviz]
    )
