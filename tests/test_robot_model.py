import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from robotics_factory.robot_model import RobotModel, RobotModelError


URDF = """<robot name="test_arm">
<link name="base"/>
<link name="arm"/>
<link name="tool"/>
<joint name="slide" type="prismatic">
  <parent link="base"/><child link="arm"/>
  <origin xyz="0 0 1"/><axis xyz="0 0 1"/>
  <limit lower="0" upper="2"/>
</joint>
<joint name="rotate" type="revolute">
  <parent link="arm"/><child link="tool"/>
  <origin xyz="1 0 0"/><axis xyz="0 0 1"/>
  <limit lower="-3.14" upper="3.14"/>
</joint>
</robot>"""


class RobotModelTests(unittest.TestCase):
    def test_forward_kinematics_composes_prismatic_and_revolute_joints(self):
        model = RobotModel.from_urdf(URDF)
        transforms = model.forward_kinematics({"slide": 0.5, "rotate": math.pi / 2})
        tool = transforms["tool"]
        self.assertAlmostEqual(tool[0][3], 1.0, places=7)
        self.assertAlmostEqual(tool[1][3], 0.0, places=7)
        self.assertAlmostEqual(tool[2][3], 1.5, places=7)
        self.assertAlmostEqual(tool[0][0], 0.0, places=7)
        self.assertAlmostEqual(tool[1][0], 1.0, places=7)

    def test_rejects_unknown_joint_and_limit_violation(self):
        model = RobotModel.from_urdf(URDF)
        with self.assertRaisesRegex(RobotModelError, "Unknown joint"):
            model.forward_kinematics({"missing": 0.1})
        with self.assertRaisesRegex(RobotModelError, "lower limit"):
            model.forward_kinematics({"slide": -0.1})

    def test_rejects_disconnected_or_multi_root_model(self):
        with self.assertRaisesRegex(RobotModelError, "exactly one root"):
            RobotModel.from_urdf('<robot name="bad"><link name="a"/><link name="b"/></robot>')

    def test_rejects_unknown_link_reference(self):
        invalid = '<robot name="bad"><link name="a"/><joint name="j" type="fixed"><parent link="a"/><child link="missing"/></joint></robot>'
        with self.assertRaisesRegex(RobotModelError, "unknown link"):
            RobotModel.from_urdf(invalid)

    def test_rejects_invalid_joint_axis(self):
        invalid = '<robot name="bad"><link name="a"/><link name="b"/><joint name="j" type="revolute"><parent link="a"/><child link="b"/><axis xyz="0 0 0"/></joint></robot>'
        with self.assertRaisesRegex(RobotModelError, "zero axis"):
            RobotModel.from_urdf(invalid)


if __name__ == "__main__":
    unittest.main()
