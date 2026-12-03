# language: zh-CN
功能: deck 本地资源边界

  @req:REQ-001 @test:test_local_asset_cannot_escape_deck_directory
  场景: 本地资源逃逸目录被拒绝
    假如 deck 引用 ../secret.txt
    当 调用 validate
    那么 返回 failed 且错误包含 escapes

  @req:REQ-002 @test:test_inline_runtime_is_accepted
  场景: 内联 runtime 被接受
    假如 deck 使用 script[data-runtime=inline]
    当 调用 validate
    那么 返回 passed
