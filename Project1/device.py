class Device:
    def __init__(self, name:int) -> None:
        self._id:int = name
        self._propagation_set:dict[int,int] = {} #target id: time
        self._all_alerts:dict[str,bool] = {} #name: status

    def get_id(self) -> int:
        """Returns device ID"""
        return self._id

    def set_target(self, target:int, time:int) -> None:
        """Sets a device as a member of the current propagation
        set along with the delay this device has when sending to the
        given target."""
        self._propagation_set[target] = time

    def propagation_set(self) -> dict[int,int]:
        """Returns the propagation set of this device."""
        return self._propagation_set

    def set_alert(self, name:str) -> None:
        """Sets an active alert in progress for this device."""
        if not (name in self._all_alerts and not self._all_alerts[name]):
            self._all_alerts[name] = True

    def cancel_alert(self, name:str) -> None:
        """Cancels an active alert (sets status to inactive) for this device."""
        if name in self._all_alerts:
            if self._all_alerts[name]:
                self._all_alerts[name] = False

    def alert_status(self, name:str) -> bool:
        """Returns the status of the given named alert."""
        return self._all_alerts[name]