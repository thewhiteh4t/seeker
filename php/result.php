<?php
header('Content-Type: text/html');

function post_field(string $name): string
{
  return isset($_POST[$name]) ? (string) $_POST[$name] : '';
}

$data = array(
  'status' => post_field('Status'),
  'lat' => post_field('Lat'),
  'lon' => post_field('Lon'),
  'acc' => post_field('Acc'),
  'alt' => post_field('Alt'),
  'dir' => post_field('Dir'),
  'spd' => post_field('Spd'));

$json_data = json_encode($data);

$f = fopen('../../logs/result.txt', 'w+');
if ($f !== false) {
  flock($f, LOCK_EX);
  ftruncate($f, 0);
  fwrite($f, $json_data);
  flock($f, LOCK_UN);
  fclose($f);
}
