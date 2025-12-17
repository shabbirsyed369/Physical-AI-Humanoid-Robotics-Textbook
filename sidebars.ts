import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // Main sidebar for the Physical AI and Humanoid Robotics textbook
  textbookSidebar: [
    {
      type: 'category',
      label: 'Introduction',
      items: ['intro'],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 1: The Robotic Nervous System (ROS 2)',
      items: [
        'robotic-nervous-system/introduction-to-ros2',
        'robotic-nervous-system/ros2-nodes-topics-services',
        'robotic-nervous-system/rclpy-urdf-integration'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 2: The Digital Twin (Gazebo & Unity)',
      items: [
        'digital-twin/physics-simulation',
        'digital-twin/environment-creation',
        'digital-twin/sensor-simulation'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 3: The AI-Robot Brain (NVIDIA Isaac)',
      items: [
        'ai-robot-brain/isaac-sim-synthetic-data',
        'ai-robot-brain/isaac-ros-vslam-navigation',
        'ai-robot-brain/nav2-bipedal-path-planning'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      items: [
        'vision-language-action/whisper-voice-commands',
        'vision-language-action/llm-cognitive-planning',
        'vision-language-action/natural-language-ros-actions'
      ],
      collapsed: false,
    }
  ],
};

export default sidebars;
