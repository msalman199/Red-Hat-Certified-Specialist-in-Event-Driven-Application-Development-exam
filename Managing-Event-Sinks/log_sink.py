#!/usr/bin/env python3
import json
from datetime import datetime
from pathlib import Path
import logging
from logging.handlers import RotatingFileHandler

class EventLogSink:
    def __init__(self, log_directory="event-logs"):
        self.log_directory = Path(log_directory)
        self.log_directory.mkdir(exist_ok=True)
        self.loggers = {}

    def setup_logger(self, event_type):
        if event_type in self.loggers:
            return self.loggers[event_type]

        logger = logging.getLogger(f"event-sink-{event_type}")
        logger.setLevel(logging.INFO)

        log_file = self.log_directory / f"{event_type}-events.log"
        handler = RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,
            backupCount=5
        )

        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)

        logger.addHandler(handler)
        self.loggers[event_type] = logger

        return logger

    def log_event(self, event_type, event_data):
        logger = self.setup_logger(event_type)

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "data": event_data
        }

        logger.info(json.dumps(log_entry))
        print(f"Logged {event_type} event: {json.dumps(log_entry)}")

        return log_entry

    def get_log_stats(self):
        stats = {}
        for log_file in self.log_directory.glob("*.log"):
            event_type = log_file.stem.replace("-events", "")
            try:
                with open(log_file, 'r') as f:
                    line_count = sum(1 for _ in f)
                stats[event_type] = line_count
            except Exception as e:
                stats[event_type] = f"Error reading file: {e}"

        return stats
