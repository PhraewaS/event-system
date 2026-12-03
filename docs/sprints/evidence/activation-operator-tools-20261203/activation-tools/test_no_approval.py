"""Pending-approval/command capability checks. No Cloud/SQL calls."""
import json,pathlib,subprocess,sys,unittest
from unittest.mock import patch
import operations
import round as round_tool
import execute as execute_tool
class PendingApproval(unittest.TestCase):
    def test_window_pending_blocks(self):
        with patch.object(operations,'load',return_value={'state':'PENDING_EXPLICIT_NEW_WINDOW_APPROVAL'}):
            with self.assertRaisesRegex(ValueError,'not approved'):operations.window()
    def test_collect_pending_does_not_start_watchdog_or_cloud(self):
        with patch.object(round_tool,'window',side_effect=ValueError('New window not approved')),patch.object(round_tool.subprocess,'Popen') as spawn:
            with self.assertRaises(ValueError):round_tool.collect()
            spawn.assert_not_called()
    def test_execute_pending_does_not_create_attempt_or_patch(self):
        with patch.object(execute_tool,'window',side_effect=ValueError('New window not approved')),patch.object(execute_tool,'OperatorClient') as client:
            with self.assertRaises(ValueError):execute_tool.execute()
            client.assert_not_called()
    def test_restore_pending_does_not_change_ingress(self):
        with patch.object(operations,'load',return_value={'state':'PENDING_EXPLICIT_NEW_WINDOW_APPROVAL'}),patch.object(operations,'get_service') as read_cloud:
            with self.assertRaisesRegex(ValueError,'not approved'):operations.restore()
            read_cloud.assert_not_called()
    def test_operator_has_no_arbitrary_shell_password_or_deploy_command(self):
        client=operations.OperatorClient()
        for args in (['gcloud','sql','users','set-password'],['gcloud','run','deploy'],['git','reset','--hard'],['powershell','-Command','anything'],['bash','release.sh']):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):client.command(args)
if __name__=='__main__':unittest.main()
