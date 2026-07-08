from collections import namedtuple
from device import Device

Event = namedtuple('Event', ['time', 'sender', 'target', 'description', 'kind', 'status'])
#e.g. 2000, 1, None, OhNo, ALERT, sending
#e.g. 2000, 1, 2, OhNo, ALERT, receiving

class Simulation:
    def __init__(self) -> None:
        self._length:int = -1
        self._current_time:int = 0
        self._devices:dict[int,Device] = {} #device id : device object
        self._scheduled_alerts:list[Event] = []

    def length(self) -> int:
        """Returns time duration of simulation"""
        return self._length

    def set_data(self, lines:list[str]) -> None:
        """Reads through given list of lines to store necessary data.
        Also stores whether the simulation will actually progress or not."""
        self._filter_text_lines(lines)

    def pass_time(self) -> None:
        """Has devices receive alerts and cancellations while
        printing their progress."""
        while len(self._scheduled_alerts)>0:
            self._scheduled_alerts = sorted(self._scheduled_alerts, key=lambda x: (x.time,x.kind))
            alert = self._scheduled_alerts.pop(0)
            self._current_time = alert.time
            if self._current_time < self.length():
                success, msg_type = self._modify_event(alert)
                self._send_or_receive_new_event(success, msg_type, alert)
            else:
                self._scheduled_alerts = []
        self._print_end()

    def _filter_text_lines(self, lines:list[str]) -> None:
        """Filters through the given text lines and ignores lines
        that begin with a hashtag (comment) or whitespace"""
        for line in lines:
            line = line.strip()
            if len(line)>0 and line[0]!='#':
                self._store_data(line)

    def _store_data(self, line:str) -> None:
        """Stores data from line into [data construct]"""
        words = line.split(' ')
        match words[0]:
            case 'LENGTH':
                self._length = int(words[1])
            case 'DEVICE':
                if int(words[1]) not in self._devices:
                    self._devices[int(words[1])] = Device(int(words[1]))
            case 'PROPAGATE':
                if int(words[1]) not in self._devices:
                    self._devices[int(words[1])] = Device(int(words[1]))
                self._devices[int(words[1])].set_target(int(words[2]), int(words[3]))
            case 'ALERT' | 'CANCEL':
                #format: time, sender dev ID, target dev ID (only for receiving), description, type, status
                self._scheduled_alerts.append(Event(int(words[3]), int(words[1]), None,
                                                    words[2], words[0], 'sending'))

    def _modify_event(self, alert:Event) -> tuple[bool,str]:
        """Modifies the sender device based on whether an alert
        or cancellation is being sent, and also returns the status of the
        device either after an alert is set or before a cancellation (essentially
        without the guaranteed change the alert of cancellation brings)."""
        sender = self._devices[alert.sender]
        msg_type = alert.kind
        success = False
        match msg_type:
            case 'ALERT':
                sender.set_alert(alert.description)
                success = sender.alert_status(alert.description)
            case 'CANCEL':
                try:
                    success = sender.alert_status(alert.description)
                except KeyError:
                    success = True
                sender.cancel_alert(alert.description)
                msg_type = 'CANCELLATION'
        return success, msg_type

    def _send_or_receive_new_event(self, success:bool, msg_type:str, alert:Event) -> None:
        """Either sends or receives new event based on event status."""
        match alert.status:
            case 'sending':
                self._send_new_event(success, msg_type, alert)
            case 'receiving':
                self._receive_new_event(msg_type, alert)

    def _send_new_event(self, success:bool, msg_type:str, alert:Event) -> None:
        """Appends a current receiving event for the device getting the
        message along with a sending event (to entire propagation set)
        for the same device. Also prints that message has been sent."""
        targets = self._devices[alert.sender].propagation_set()

        for target in self._devices[alert.sender].propagation_set():  # target is a device ID
            if success:
                self._scheduled_alerts.append(Event((int(self._current_time) + int(targets[target])),
                                                    alert.sender, target, alert.description, alert.kind,
                                                    'receiving'))
                self._scheduled_alerts.append(Event((int(self._current_time) + int(targets[target])),
                                                    target, None, alert.description, alert.kind,
                                                    'sending'))

                print(f'@{str(self._current_time)}: #{alert.sender} '
                      f'SENT {msg_type} TO #{target}: {alert.description}')

    def _receive_new_event(self, msg_type:str, alert:Event) -> None:
        """Prints message to indicate event has been received"""
        print(f'@{str(self._current_time)}: #{alert.target} RECEIVED '
              f'{msg_type} FROM #{alert.sender}: {alert.description}')

    def _print_end(self) -> None:
        """Prints the end of the simulation."""
        if self._length != -1:
            print('@' + str(self.length()) + ': END')