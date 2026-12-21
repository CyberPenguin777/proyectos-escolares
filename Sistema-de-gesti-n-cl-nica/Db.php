<?php
     define('_HOST_NAME','localhost');
     define('_DATABASE_USER_NAME','REDACTED');
     define('_DATABASE_PASSWORD','REDACTED');
     define('_DATABASE_NAME','dbtest');
      
     $MySQLiconn = new MySQLi(_HOST_NAME,
                              _DATABASE_USER_NAME,
                              _DATABASE_PASSWORD,
                              _DATABASE_NAME);
  
     if($MySQLiconn->connect_errno)
     {
       die("ERROR := ".$MySQLiconn->connect_error);
     }
?>
