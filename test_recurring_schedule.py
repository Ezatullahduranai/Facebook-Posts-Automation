import unittest
from datetime import datetime, timedelta

from Modules.Schedule import calculate_recurring_dates


class RecurringScheduleTests(unittest.TestCase):
    def test_five_slots_span_exactly_24_hours(self):
        start = datetime(2026, 12, 22, 9, 0, 0)

        slots = calculate_recurring_dates(start)

        self.assertEqual(
            [slot.strftime('%H:%M') for slot in slots],
            ['09:00', '13:48', '18:36', '23:24', '04:12']
        )
        self.assertEqual((slots[-1] - start).total_seconds(), 19 * 3600 + 12 * 60)

    def test_next_start_repeats_after_full_cycle(self):
        start = datetime(2026, 12, 22, 9, 0, 0)
        slots = calculate_recurring_dates(start)

        next_cycle = slots[-1] + timedelta(minutes=288)

        self.assertEqual(next_cycle.strftime('%d/%m/%y %H:%M'), '23/12/26 09:00')


if __name__ == '__main__':
    unittest.main()
