import unittest

from core.cli import CliApp


class ExitCommandTests(unittest.IsolatedAsyncioTestCase):
    async def test_exit_command_stops_without_running_agent(self):
        class Session:
            async def prompt_async(self, _prompt):
                return " /exit "

        class Agent:
            async def run(self, _user_input):
                raise AssertionError("The agent should not process /exit")

        cli = CliApp.__new__(CliApp)
        cli.session = Session()
        cli.agent = Agent()

        await cli.run()


if __name__ == "__main__":
    unittest.main()
