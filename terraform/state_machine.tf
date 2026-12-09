resource "aws_sfn_state_machine" "pipeline" {
  name     = "quill-tf-pipeline"
  role_arn = aws_iam_role.pipeline.arn

  definition = templatefile("${path.module}/pipeline.asl.json.tftpl", {
    topic_arn = aws_sns_topic.alerts.arn
  })
}
