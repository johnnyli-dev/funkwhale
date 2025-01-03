# Library drop in favor of playlist

## Issue

We now have playlist, use complained about library not being clearly defined.

## Proposed solution

## Backend

A new endpoint to move upload from one library to another : `PATCH` on `api/v2/uploads/bulk-update` with `[{"uuid": "uuid1", "privacy_level": "public"}]`
