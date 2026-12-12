import type { Server } from 'bun'

import * as Context from 'effect/Context'
import * as Layer from 'effect/Layer'

export class ServerContext extends Context.Service<
  ServerContext,
  Server<{ topic: string }>
>()('shared/application/ServerContext') {
  public static readonly layer = (server: Server<{ topic: string }>) =>
    Layer.succeed(this, server)
}
