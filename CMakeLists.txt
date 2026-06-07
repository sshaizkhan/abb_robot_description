cmake_minimum_required(VERSION 3.8)
project(abb_robot_descriptions)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf launch rviz config meshes
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
