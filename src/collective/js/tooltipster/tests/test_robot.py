"""Robot suites of tests/robot."""

from collective.js.tooltipster.testing import (
    COLLECTIVE_JS_TOOLTIPSTER_ACCEPTANCE_TESTING,
)
from plone.app.testing import ROBOT_TEST_LEVEL
from plone.testing import layered

import os
import robotsuite
import unittest


def test_suite():
    suite = unittest.TestSuite()
    robot_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot")
    for name in sorted(os.listdir(robot_dir)):
        if name.startswith("test_") and name.endswith(".robot"):
            robottestsuite = robotsuite.RobotTestSuite(os.path.join("robot", name))
            robottestsuite.level = ROBOT_TEST_LEVEL
            suite.addTests(
                [
                    layered(
                        robottestsuite,
                        layer=COLLECTIVE_JS_TOOLTIPSTER_ACCEPTANCE_TESTING,
                    )
                ]
            )
    return suite
