// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Foundations of Physical AI',
      items: ['foundations/intro', 'foundations/key-concepts'],
    },
    {
      type: 'category',
      label: 'ROS 2',
      items: ['ros2/intro', 'ros2/basics'],
    },
    {
      type: 'category',
      label: 'Gazebo/Unity Simulation',
      items: ['simulation/intro', 'simulation/basics'],
    },
    {
      type: 'category',
      label: 'NVIDIA Isaac Sim / Isaac ROS',
      items: ['isaac-sim/intro', 'isaac-sim/basics'],
    },
    {
      type: 'category',
      label: 'Humanoid Robotics',
      items: ['humanoid/intro', 'humanoid/basics'],
    },
    {
      type: 'category',
      label: 'Vision-Language-Action',
      items: ['vla/intro', 'vla/basics'],
    },
    {
      type: 'category',
      label: 'Conversational Robotics',
      items: ['conversational/intro', 'conversational/basics'],
    },
    {
      type: 'category',
      label: 'Capstone Project',
      items: ['capstone/intro', 'capstone/project'],
    },
  ],
};

export default sidebars;