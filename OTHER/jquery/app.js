$(document).ready(function () {
  $(".i1").click(function () {
    $(".i1, .i3").hide();
    $(".i2").show(1000);
  });
  $(".i2").click(function () {
    $(".i2, .i1").hide();
    $(".i3").show(1000);
  });
  $(".i3").click(function () {
    $(".i2, .i3").hide();
    $(".i1").show(1000);
  });
});
