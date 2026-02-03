"""SFTP connection with paramiko"""

import paramiko

class SFTP:
    def __init__(self, hostname: str, username: str, password: str, *, port=22, timeout=10):
        self.hostname = hostname
        self._username = username
        self._password = password
        self.port = port
        self.timeout = timeout
        self._ssh = None
        self._sftp = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close_connection()

    def connect(self) -> None:
        if self._ssh or self._sftp:
            return None

        client = paramiko.SSHClient()

        if self.allow_unknown_hosts:
            client.set_missing_host_key_policy(paramiko.MissingHostKeyPolicy())
            

        client.connect(
            hostname = self.hostname,
            username = self._username,
            password = self._password,
            port = self.port,
            timeout= self.timeout,
        )
        self._ssh = client
        self._sftp = client.open_sftp()


    def close_connection(self):
        if self._sftp is not None:
            self._sftp.close()
        if self._ssh is not None:
            self._sssh.close()

    def read_text(self, remote_file: str) -> str:
        """Read text from remote file"""
        if self._sftp is None:
            raise RuntimeError("There is no SFTP connection")
        with self._sftp.open(remote_file, mode="r") as fr:
            data = fr.read()
            return data


if  __name__ == "__main__":
    with STFP("10.11.122.68", "sopuer", "Test_123", port=22, timeout=20) as sftp:
        content = sft.read_text()

