<?php
header('Content-Type: text/html');

function post_field(string $name): string
{
  return isset($_POST[$name]) ? (string) $_POST[$name] : '';
}

function getUserIP(): string
{
  // Get real visitor IP
  if (isset($_SERVER['HTTP_CF_CONNECTING_IP'])) {
    $_SERVER['REMOTE_ADDR'] = $_SERVER['HTTP_CF_CONNECTING_IP'];
    $_SERVER['HTTP_CLIENT_IP'] = $_SERVER['HTTP_CF_CONNECTING_IP'];
  }

  $client = $_SERVER['HTTP_CLIENT_IP'] ?? null;
  $forward = $_SERVER['HTTP_X_FORWARDED_FOR'] ?? null;
  $remote = $_SERVER['REMOTE_ADDR'] ?? '';

  if (filter_var($client, FILTER_VALIDATE_IP)) {
    return $client;
  }
  if (filter_var($forward, FILTER_VALIDATE_IP)) {
    return $forward;
  }
  return $remote;
}

$data = array(
  'platform' => post_field('Ptf'),
  'browser' => post_field('Brw'),
  'cores' => post_field('Cc'),
  'ram' => post_field('Ram'),
  'vendor' => post_field('Ven'),
  'render' => post_field('Ren'),
  'ip' => getUserIP(),
  'ht' => post_field('Ht'),
  'wd' => post_field('Wd'),
  'os' => post_field('Os'));

$json_data = json_encode($data);

$f = fopen('../../logs/info.txt', 'w+');
if ($f !== false) {
  flock($f, LOCK_EX);
  ftruncate($f, 0);
  fwrite($f, $json_data);
  flock($f, LOCK_UN);
  fclose($f);
}
