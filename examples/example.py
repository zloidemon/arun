from arun import ARun, ARunService
import asyncio
import logging


log = logging.getLogger('application')


class NewApp(ARunService):
    def __init__(self, loop=None, **kwargs):
        self.loop = loop
        self.config = kwargs['config']
        self.stats = kwargs['stats']
        self.reconfig = kwargs['reconfig']
        self.args = kwargs['args']

    @property
    def signals(self):
        sigs = {
            'SIGTERM': lambda signal, frame: self.reconfig('custom sig'),
        }
        return sigs

    async def display_date(self):
        self.stats['xxx'] = 0
        while True:
            log.error('%s',
                      self.config.get('main', 'test'),
                      extra={'code': '33010'})
            self.stats['xxx'] += 1
            await asyncio.sleep(1)

    async def run(self):
        await self.display_date()


args = {
    '--example': {'help': 'Example argument'}
}

errors = {
    '33010': 'Example error'
}
ARun(name='application',
     description='Example application',
     args=args,
     errordb=errors).start(NewApp)
