package axonpush

import (
	"context"
	"iter"
)

// Pages iterates over a cursor-paginated listing. fetch receives the cursor
// ("" for the first page) and returns the page's items and the next cursor,
// "" when there are no more pages. Iteration stops at the first error, which
// is yielded with a zero item. Pages fetches lazily: breaking out of the
// loop stops fetching.
func Pages[T any](ctx context.Context, fetch func(ctx context.Context, cursor string) (items []T, next string, err error)) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		cursor := ""
		for {
			items, next, err := fetch(ctx, cursor)
			if err != nil {
				var zero T
				yield(zero, err)
				return
			}
			for _, it := range items {
				if !yield(it, nil) {
					return
				}
			}
			if next == "" || next == cursor {
				return
			}
			cursor = next
		}
	}
}

// AllSpans iterates over every span of a trace, following nextCursor page by
// page. params sets the page size; its Cursor is ignored.
func (s *TracesService) AllSpans(ctx context.Context, traceID string, params *TracesGetParams) iter.Seq2[EventDTO, error] {
	return Pages(ctx, func(ctx context.Context, cursor string) ([]EventDTO, string, error) {
		p := TracesGetParams{Cursor: cursor}
		if params != nil {
			p.Limit = params.Limit
		}
		page, err := s.Get(ctx, traceID, &p)
		if err != nil || page == nil {
			return nil, "", err
		}
		if !page.HasMore {
			return page.Spans, "", nil
		}
		return page.Spans, page.NextCursor, nil
	})
}

// AllEvents iterates over a session's timeline, following nextCursor page by
// page. params sets filters and page size; its Cursor and Offset are ignored.
func (s *TelemetryService) AllEvents(ctx context.Context, sessionID string, params *TelemetryTimelineParams) iter.Seq2[EventDTO, error] {
	return Pages(ctx, func(ctx context.Context, cursor string) ([]EventDTO, string, error) {
		var p TelemetryTimelineParams
		if params != nil {
			p = *params
		}
		p.Cursor, p.Offset = cursor, 0
		page, err := s.Timeline(ctx, sessionID, &p)
		if err != nil || page == nil {
			return nil, "", err
		}
		if !page.HasMore {
			return page.Events, "", nil
		}
		return page.Events, page.NextCursor, nil
	})
}
