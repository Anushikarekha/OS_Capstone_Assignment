import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from os_simulator.scheduling import fcfs, sjf_non_preemptive, round_robin
from os_simulator.memory import allocate
from os_simulator.deadlock import bankers_safety
from os_simulator.disk import schedule

class TestScheduling(unittest.TestCase):
    def setUp(self):
        self.p = [{"pid":"P1","arrival":0,"burst":5},
                  {"pid":"P2","arrival":1,"burst":3}]
    def test_fcfs_waiting(self):
        self.assertEqual(fcfs(self.p)["average_waiting"], 2.0)
    def test_sjf_runs_short_job_when_available(self):
        r = sjf_non_preemptive(self.p)
        self.assertEqual(r["gantt"][0]["pid"], "P1")
        self.assertEqual(r["gantt"][1]["pid"], "P2")
    def test_round_robin_completes_all(self):
        self.assertEqual(len(round_robin(self.p, 2)["processes"]), 2)
    def test_invalid_quantum(self):
        with self.assertRaises(ValueError): round_robin(self.p, 0)

class TestMemory(unittest.TestCase):
    def test_first_fit(self):
        r = allocate([100, 500], [90, 400], "first_fit")
        self.assertEqual([x["status"] for x in r["allocations"]], ["ALLOCATED","ALLOCATED"])
    def test_unallocated(self):
        self.assertEqual(allocate([10], [20])["allocations"][0]["status"], "NOT ALLOCATED")

class TestDeadlock(unittest.TestCase):
    def test_safe_snapshot(self):
        r = bankers_safety([1], [[0],[1]], [[1],[1]])
        self.assertTrue(r["safe"])
    def test_unsafe_snapshot(self):
        r = bankers_safety([0], [[1]], [[2]])
        self.assertFalse(r["safe"])

class TestDisk(unittest.TestCase):
    def test_fcfs_movement(self):
        self.assertEqual(schedule([10,20], 0, "fcfs")["total_head_movement"], 20)
    def test_sstf(self):
        self.assertEqual(schedule([10,90], 50, "sstf")["service_order"], [10,90])

if __name__ == "__main__":
    unittest.main()
