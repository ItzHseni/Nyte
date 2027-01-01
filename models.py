from sqlmodel import SQLModel, Field

class Warn(SQLModel, table=True):
    warn_id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    moderator_id: int = Field(index=True)
    proof: str | None = None
    reason: str | None = None

class Mute(SQLModel, table=True):
    mute_id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    moderator_id: int = Field(index=True)
    proof: str | None = None
    reason: str | None = None

class Ban(SQLModel, table=True):
    ban_id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    moderator_id: int = Field(index=True)
    proof: str | None = None
    reason: str | None = None

class GuildSettings(SQLModel, table=True):
    guild_id: int | None = Field(default=None, primary_key=True)
    moderation_channel: int | None = Field(index=True, default=None)