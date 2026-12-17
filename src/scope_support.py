from talon import Module, actions

mod = Module()


@mod.action_class
class Actions:
    def cursorless_get_scope_support() -> list[dict]:
        """Return the live scope-support list for the active VS Code editor.

        Each entry has keys: scopeType, spokenForm, humanReadableName,
        isLanguageSpecific, support, iterationScopeSupport. `support` and
        `iterationScopeSupport` are strings: one of
        'supportedAndPresentInEditor', 'supportedButNotPresentInEditor',
        'supportedLegacy', 'unsupported'.
        """
        return (
            actions.user.private_cursorless_run_rpc_command_get(
                "cursorless.getScopeSupport"
            )
            or []
        )

    def cursorless_get_scopes_at_cursor() -> list[dict]:
        """Return supported scopes whose ranges contain the primary cursor.

        Each entry has keys: scopeType, spokenForm, humanReadableName,
        isLanguageSpecific, atCursor (bool). Unsupported scope types are not
        included. Returns [] when there is no active editor.
        """
        return (
            actions.user.private_cursorless_run_rpc_command_get(
                "cursorless.getScopesAtCursor"
            )
            or []
        )
